# 数据与评估约定

[文档首页](../README.md)

RecAct 参照 RecBole 3.0 拆分 Dataset、Model/Agent 和 Evaluator，并用 YAML 注册数据集和实验。模型与训练入口随各课题放在 `projects/`，共享评价独立运行。RecBole 3.0 本身使用 Hydra 和组件注册，经典 RecBole 使用 typed atomic files（.inter/.item）。本仓库目前的接入格式是下面的 JSONL。 [RecBole 3.0 架构](https://github.com/RUCAIBox/RecBole3.0/blob/main/docs/architecture-v2.md) · [Atomic Files](https://recbole.io/docs/user_guide/data/atomic_files.html)

首批三个数据集使用 CoLaGR 冻结的 Amazon Reviews 2023 5-core last-out 缓存。适配器检查原 ID 映射、用户序列、商品文本和三位 SID 的文件哈希。按原用户遍历顺序，尾两件分别用于验证与测试，更早的事件按历史前缀展开为训练请求。输入使用最近 20 件，保持原顺序。ASIN、原内部 ID、SID、`sample_id` 对应的每个 split 行号均保留。`[PAD]` 的 ID 为零，目录只包含真实商品。缓存只提供事件顺序，导出省略时间戳和评分。用到 Trie 或权重的实验应在项目内登记相应版本和哈希。

`data/<dataset>/` 下共享 `items.jsonl`，三个 split 分别有自己的请求和标签文件。训练使用训练标签。推理只传请求与获准的目录/来源，验证和测试标签交给 evaluator。评价配置选择 `dataset`、`protocol: colagr-amazon2023-5core-last-out`、`split`、`cutoffs` 和各条件排名文件。

| JSONL 文件 | 字段 | 访问方 |
|---|---|---|
| items | item_id、original_item_id、sid、metadata_text | Data/Model/Agent/Evaluator |
| interactions（可选预处理入口） | user_id、item_id，可选 timestamp、label | Dataset，按数据划分读取 |
| requests | request_id、user_id、original_user_id、history，可扩充合法请求条件 | Model/Agent/Evaluator |
| labels | request_id、target_item_id | 训练或 evaluator，取决于 split |
| ranked outputs | request_id、items，保持原排序 | Producer/Evaluator |

首版 evaluator 要求每个对照覆盖相同请求，商品来自同一目录且无重复。空数组可表示该请求没有输出；漏掉整条请求会报错。按单目标计算 Recall@K、NDCG@K，并按同一请求计算原命中损失和新增命中。YAML 中第一个对照作为基线。单目标评价只用于这种 next-item 协议。对话、模拟器与多目标任务要独立定义评价。

工具项目同时记录请求与状态 ID、动作和参数、回执引用、成功/失败、回退、实际调用、延迟以及可用预算。用同后端、同样本和同候选协议比较 Static、Preplanned、Blind、Adaptive 时，应注明不同条件实际消耗是否相等。模拟器工作另报校准与独立留出表现。

## T5-SID 模型资产

`--asset-root` 指向开发者自己准备的目录。模型使用与准备好的商品目录相同的 SID 编码。通过以下文件提供模型及其对应关系。

| 文件 | 内容 |
|---|---|
| `model_config.json` | `config` 包含 T5 结构参数，`tokenizer` 包含词表大小、特殊标记、最大输入长度和各层码本大小。 |
| `checkpoint.pt` | PyTorch 权重，`model` 字段包含以 `t5.` 开头的 T5 权重键。 |
| `sid/level_token_ids.pt` | 按 SID 层级排列的合法 token 张量。 |
| `sid/valid_prefix_trie.json` | 前缀到合法下一码的映射。根前缀是空字符串，其他前缀用逗号拼接 token ID。 |
| `manifest.json` | `dataset` 填对应配置名，`sha256` 以以上四个相对路径为键记录文件的 SHA-256。 |

推理入口会校验数据集、资产哈希和前缀树是否与商品目录匹配。新资产请单独分发并记录来源。
