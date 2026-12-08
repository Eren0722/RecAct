"""Frozen T5-SID inference from a supplied model and catalogue bundle."""

import json

import torch
from transformers import T5Config, T5ForConditionalGeneration

from ...data.colagr import sha256


class T5SID:
    """Generate legal catalogue SIDs using beam search."""

    def __init__(self, config, assets, catalog, device):
        manifest = json.loads((assets / "manifest.json").read_text(encoding="utf-8"))
        asset_names = {
            "model_config.json", "checkpoint.pt",
            "sid/level_token_ids.pt", "sid/valid_prefix_trie.json",
        }
        fingerprints = manifest["sha256"]
        if manifest["dataset"] != config["dataset"] or set(fingerprints) != asset_names:
            raise ValueError("T5-SID asset manifest does not match the dataset and required files")
        for name, fingerprint in fingerprints.items():
            if sha256(assets / name) != fingerprint:
                raise ValueError(f"T5-SID asset does not match the frozen release: {name}")

        model_config = json.loads((assets / "model_config.json").read_text(encoding="utf-8"))
        parameters = model_config["config"]
        tokenizer = model_config["tokenizer"]
        t5_config = T5Config(
            **{name: parameters[name] for name in (
                "num_layers", "num_decoder_layers", "d_model", "d_ff", "num_heads",
                "d_kv", "dropout_rate", "activation_function", "feed_forward_proj",
            )},
            vocab_size=tokenizer["vocab_size"],
            pad_token_id=tokenizer["padding_token"],
            eos_token_id=tokenizer["eos_token"],
            decoder_start_token_id=0,
            n_positions=tokenizer["max_token_seq_len"],
        )
        self.device = torch.device(device)
        self.beam_size = config["beam_size"]
        self.sequence_size = tokenizer["max_token_seq_len"]
        self.history_size = (self.sequence_size - 2) // tokenizer["n_digit"]
        self.user_token_start = sum(tokenizer["codebook_sizes"]) + 1
        self.user_token_count = tokenizer["eos_token"] - self.user_token_start
        self.level_tokens = tuple(torch.as_tensor(level, dtype=torch.long, device=self.device)
                                  for level in torch.load(assets / "sid/level_token_ids.pt",
                                                          map_location="cpu", weights_only=True))
        sizes = tuple(tokenizer["codebook_sizes"])
        if self.user_token_count <= 0 or len(self.level_tokens) != len(sizes):
            raise ValueError("Invalid source tokenizer specification")

        offsets = [1]
        for size in sizes[:-1]:
            offsets.append(offsets[-1] + size)
        self.item_to_sid = {
            item: tuple(code + offset for code, offset in zip(row["sid"], offsets, strict=True))
            for item, row in catalog.items()
        }
        self.sid_to_item = {sid: item for item, sid in self.item_to_sid.items()}
        if len(self.sid_to_item) != len(catalog):
            raise ValueError("The catalogue contains SID collisions")
        reverse_levels = [
            {token: index for index, token in enumerate(tokens.tolist())}
            for tokens in self.level_tokens
        ]
        if any(not lookup or len(lookup) != len(tokens) or
               any(token < offset or token >= offset + size for token in lookup)
               for lookup, tokens, offset, size in zip(reverse_levels, self.level_tokens, offsets, sizes)):
            raise ValueError("Frozen score columns do not match the SID token ranges")
        self.prefix_masks = self._load_prefix_masks(assets, reverse_levels)

        weights = torch.load(assets / "checkpoint.pt", map_location="cpu", weights_only=True)
        t5_weights = {name[3:]: value for name, value in weights["model"].items()
                      if name.startswith("t5.")}
        self.t5 = T5ForConditionalGeneration(t5_config)
        self.t5.load_state_dict(t5_weights, strict=True)
        self.t5.to(device=self.device, dtype=torch.float32).eval().requires_grad_(False)

    def _load_prefix_masks(self, assets, reverse_levels):
        stored = json.loads(
            (assets / "sid/valid_prefix_trie.json").read_text(encoding="utf-8")
        )
        expected = {}
        for sid in self.sid_to_item:
            for level, token in enumerate(sid):
                expected.setdefault(sid[:level], set()).add(token)
        trie = {tuple(map(int, key.split(","))) if key else (): set(tokens)
                for key, tokens in stored.items()}
        if trie != expected:
            raise ValueError("The prepared catalogue and frozen SID trie differ")
        masks = {}
        for prefix, tokens in trie.items():
            lookup = reverse_levels[len(prefix)]
            mask = torch.zeros(len(lookup), dtype=torch.bool)
            mask[[lookup[token] for token in tokens]] = True
            masks[prefix] = mask
        return masks

    def encode_request(self, user_id, history):
        if type(user_id) is not int or user_id < 1:
            raise ValueError("T5-SID requires a positive original_user_id")
        if not isinstance(history, list):
            raise ValueError("T5-SID requires an ordered list of item IDs")
        tokens = [self.user_token_start + user_id % self.user_token_count]
        for item in history[-self.history_size:]:
            tokens.extend(self.item_to_sid[item])
        tokens.append(self.t5.config.eos_token_id)
        padding = self.sequence_size - len(tokens)
        mask = [1] * len(tokens) + [0] * padding
        return tokens + [self.t5.config.pad_token_id] * padding, mask

    @torch.inference_mode()
    def generate_tokens(self, tokens, mask):
        inputs = torch.tensor([tokens], dtype=torch.long, device=self.device)
        attention = torch.tensor([mask], dtype=torch.long, device=self.device)
        encoder = self.t5.encoder(input_ids=inputs, attention_mask=attention, return_dict=True)
        prefixes = [()]
        scores = torch.zeros(1, device=self.device)
        for level, level_tokens in enumerate(self.level_tokens):
            current_beams = len(prefixes)
            decoder_ids = torch.tensor(
                [(self.t5.config.decoder_start_token_id, *prefix) for prefix in prefixes],
                dtype=torch.long, device=self.device,
            )
            hidden = self.t5.decoder(
                input_ids=decoder_ids,
                encoder_hidden_states=encoder.last_hidden_state.repeat_interleave(current_beams, 0),
                encoder_attention_mask=attention.repeat_interleave(current_beams, 0),
                return_dict=True,
                use_cache=False,
            ).last_hidden_state[:, -1]
            if self.t5.config.tie_word_embeddings:
                hidden = hidden * (self.t5.model_dim ** -0.5)
            logits = self.t5.lm_head(hidden).index_select(-1, level_tokens)
            log_probs = torch.log_softmax(logits, dim=-1)
            allowed = torch.stack([self.prefix_masks[prefix] for prefix in prefixes]).to(self.device)
            candidates = scores[:, None] + log_probs.masked_fill(~allowed, float("-inf"))
            scores, flat_indices = torch.topk(
                candidates.flatten(), min(self.beam_size, candidates.numel())
            )
            viable = torch.isfinite(scores)
            flat_indices, scores = flat_indices[viable], scores[viable]
            parents = (flat_indices // len(level_tokens)).tolist()
            next_tokens = level_tokens[flat_indices % len(level_tokens)].tolist()
            prefixes = [prefixes[parent] + (token,) for parent, token in zip(parents, next_tokens)]
        return prefixes, scores.tolist()

    def recommend(self, request):
        inputs = self.encode_request(request["original_user_id"], request["history"])
        paths, scores = self.generate_tokens(*inputs)
        return {
            "request_id": request["request_id"],
            "items": [self.sid_to_item[path] for path in paths],
            "scores": scores,
        }
