const topic = document.querySelector("#library-topic");
const search = document.querySelector("#library-search");
const code = document.querySelector("#library-code");
const controls = document.querySelector("#library-controls");
const status = document.querySelector("#library-status");
const list = document.querySelector("#library-list");

function node(tag, label, className) {
  const element = document.createElement(tag);
  element.textContent = label;
  if (className) element.className = className;
  return element;
}

function link(label, url) {
  const anchor = node("a", label);
  anchor.href = url;
  return anchor;
}

function paperRow(paper, labels, resources) {
  const row = document.createElement("li");
  row.id = paper.id;
  const heading = node("h2", "");
  heading.append(link(paper.name, paper.publication || paper.preprint));
  const meta = node("p", [paper.year, ...paper.topics.map(key => labels[key])].join(" · "), "paper-meta");
  const sources = node("p", "", "paper-code");
  const links = [];
  if (paper.publication) links.push(link(paper.venue, paper.publication));
  if (paper.preprint) links.push(link("arXiv", paper.preprint));
  if (paper.resourceUrl) links.push(link(resources[paper.resource], paper.resourceUrl));
  links.forEach((source, index) => {
    if (index) sources.append(" · ");
    sources.append(source);
  });
  row.append(meta, heading, sources);
  return row;
}

async function loadLibrary() {
  try {
    const response = await fetch("site/library.json");
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const { groups, resourceLabels, papers } = await response.json();
    const labels = Object.assign({}, ...Object.values(groups));
    const filters = {};
    for (const [index, [name, branches]] of Object.entries(groups).entries()) {
      const group = document.createElement("optgroup");
      group.label = name;
      const groupKey = `section-${index + 3}`;
      filters[groupKey] = Object.keys(branches);
      group.append(new Option(`全部 · ${name}`, groupKey));
      for (const [key, label] of Object.entries(branches)) {
        filters[key] = [key];
        group.append(new Option(label, key));
      }
      topic.append(group);
    }

    function render() {
      const words = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
      const selected = filters[topic.value] || [];
      const matches = papers.filter(paper => {
        const searchable = [
          paper.name, paper.year, paper.venue, paper.preprint, paper.id,
          ...paper.topics.map(key => labels[key]),
        ].join(" ").toLowerCase();
        return (!selected.length || selected.some(key => paper.topics.includes(key)))
          && (!code.checked || paper.resource === "code")
          && words.every(word => searchable.includes(word));
      });
      list.replaceChildren(...matches.map(paper => paperRow(paper, labels, resourceLabels)));
      status.textContent = matches.length
        ? `显示 ${matches.length} / ${papers.length} 篇`
        : "没有匹配论文，可切换方向或调整搜索词。";
    }

    const params = new URLSearchParams(location.search);
    if (Object.hasOwn(filters, params.get("topic"))) topic.value = params.get("topic");
    for (const filter of [topic, search, code]) filter.addEventListener("input", render);
    topic.addEventListener("change", () => {
      const url = new URL(location.href);
      if (topic.value) url.searchParams.set("topic", topic.value);
      else url.searchParams.delete("topic");
      history.replaceState(null, "", url);
    });
    controls.hidden = false;
    render();
  } catch {
    status.replaceChildren(
      "论文库加载失败。请在 ",
      link("GitHub 论文库", "https://github.com/Eren0722/RecAct/blob/main/papers/library.md"),
      " 查看。",
    );
  }
}

loadLibrary();
