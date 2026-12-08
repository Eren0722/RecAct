"use strict";

const weeklyFeed = "https://raw.githubusercontent.com/Eren0722/RecAct/weekly-papers/papers/weekly/latest.json";
const topicLabels = new Map([
  ["memory", "记忆"],
  ["tools", "工具"],
  ["planning", "规划"],
  ["simulation", "模拟"],
  ["evaluation", "评测"],
  ["self-improvement", "自改进"],
  ["agentic-recommendation", "Agentic Rec"],
]);
const controls = document.getElementById("weekly-controls");
const search = document.getElementById("paper-search");
const topic = document.getElementById("paper-topic");
const publicationDate = document.getElementById("week-date");
const list = document.getElementById("paper-list");
const status = document.getElementById("weekly-status");
const retry = document.getElementById("weekly-retry");
let papers = [];

function isDate(value) {
  return typeof value === "string" && /^\d{4}-\d{2}-\d{2}$/.test(value);
}

function isPaper(entry) {
  if (!entry || typeof entry.title !== "string" || !entry.title.trim() ||
      typeof entry.url !== "string" || !Array.isArray(entry.authors) ||
      !entry.authors.every((name) => typeof name === "string") ||
      !isDate(entry.published) || !topicLabels.has(entry.topic) ||
      typeof entry.summary !== "string") {
    return false;
  }
  try {
    const url = new URL(entry.url);
    return url.origin === "https://arxiv.org" && url.pathname.startsWith("/abs/");
  } catch {
    return false;
  }
}

function createTextElement(tag, value, className = "") {
  const element = document.createElement(tag);
  element.textContent = value;
  if (className) element.className = className;
  return element;
}

function paperRow(paper) {
  const item = document.createElement("li");
  const header = document.createElement("h3");
  const title = createTextElement("a", paper.title);
  title.href = paper.url;
  header.append(title);
  item.append(
    createTextElement("p", `${paper.published} · ${topicLabels.get(paper.topic)}`, "paper-meta"),
    header,
    createTextElement("p", paper.authors.join(" · "), "paper-authors"),
  );
  if (paper.summary.trim()) {
    const details = document.createElement("details");
    const abstract = createTextElement("p", paper.summary);
    abstract.lang = "en";
    details.append(createTextElement("summary", "查看摘要节选"), abstract);
    item.append(details);
  }
  return item;
}

function refreshResults() {
  const query = search.value.trim().toLocaleLowerCase();
  const matching = papers.filter((paper) => {
    return (!topic.value || paper.topic === topic.value) &&
      [paper.title, ...paper.authors].some((value) => value.toLocaleLowerCase().includes(query));
  });
  list.replaceChildren(...matching.map(paperRow));
  if (!papers.length) {
    status.textContent = "该周未发现符合筛选条件的论文。";
  } else if (!matching.length) {
    status.textContent = "没有匹配的论文。试试其他关键词或研究方向。";
  } else {
    status.textContent = `显示 ${matching.length} / ${papers.length} 篇候选论文`;
  }
}

async function loadWeekly() {
  retry.hidden = true;
  controls.hidden = true;
  status.textContent = "正在加载论文周报…";
  try {
    const response = await fetch(weeklyFeed, {
      cache: "no-cache",
      signal: AbortSignal.timeout(10000),
    });
    if (!response.ok) throw new Error(`Weekly feed: HTTP ${response.status}`);
    const report = await response.json();
    if (!isDate(report?.week_start) || !isDate(report.week_end) ||
        !Array.isArray(report.papers) || !report.papers.every(isPaper)) {
      throw new Error("Invalid weekly feed");
    }

    papers = report.papers;
    publicationDate.textContent = `${report.week_start} — ${report.week_end}`;
    const availableTopics = new Set(papers.map((paper) => paper.topic));
    topic.replaceChildren(
      new Option("全部方向", ""),
      ...[...topicLabels]
        .filter(([key]) => availableTopics.has(key))
        .map(([key, label]) => new Option(label, key)),
    );
    search.value = "";
    controls.hidden = false;
    refreshResults();
  } catch {
    papers = [];
    list.replaceChildren();
    status.textContent = "暂时无法加载周报。可以重试，或在 GitHub 查阅历史周报。";
    retry.hidden = false;
  }
}

retry.addEventListener("click", loadWeekly);
search.addEventListener("input", refreshResults);
topic.addEventListener("change", refreshResults);
loadWeekly();
