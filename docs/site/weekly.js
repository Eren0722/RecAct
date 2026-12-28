"use strict";

const feed = "https://raw.githubusercontent.com/Eren0722/RecAct/weekly-papers/papers/weekly/";
const topics = new Map([
  ["memory", "记忆"], ["tools", "工具"], ["planning", "规划"],
  ["simulation", "模拟"], ["evaluation", "评测"], ["self-improvement", "自改进"],
]);
const controls = document.getElementById("weekly-controls");
const period = document.getElementById("paper-week");
const older = document.getElementById("week-older");
const newer = document.getElementById("week-newer");
const search = document.getElementById("paper-search");
const dateLabel = document.getElementById("week-date");
const list = document.getElementById("paper-list");
const status = document.getElementById("weekly-status");
const retry = document.getElementById("weekly-retry");

let month;
let report;
let selection = 0;
let request = 0;

const isoDate = /^\d{4}-\d{2}-\d{2}$/;
const arxivId = /^(\d{4}\.\d{4,5}|[a-z][a-z.-]*\/\d{7})$/;
const doiId = /^10\.\d{4,9}\/[a-z\d._;-]+$/i;
const neuripsId = /^neurips:(\d{4}):(\d+)$/;

function paperRow(paper) {
  const item = document.createElement("li");
  const heading = document.createElement("h2");
  const title = document.createElement("a");
  const poster = neuripsId.exec(paper.id);
  if (poster) {
    title.href = `https://neurips.cc/virtual/${poster[1]}/poster/${poster[2]}`;
  } else {
    title.href = arxivId.test(paper.id) ? `https://arxiv.org/abs/${paper.id}` : `https://doi.org/${paper.id}`;
  }
  title.textContent = paper.title;
  heading.append(title);

  const meta = document.createElement("p");
  meta.className = "paper-meta";
  meta.textContent = [paper.published, paper.venue, topics.get(paper.topic) || "Agentic Rec", ...paper.authors].filter(Boolean).join(" · ");
  item.append(heading, meta);

  if (/^https:\/\/github\.com\/[\w.-]+\/[\w.-]+$/.test(paper.code) ||
      /^https:\/\/anonymous\.4open\.science\/r\/[A-Za-z0-9][A-Za-z0-9_-]*\/$/.test(paper.code)) {
    const code = document.createElement("a");
    code.className = "paper-code";
    code.href = paper.code;
    code.textContent = "作者代码 ↗";
    item.append(code);
  }
  return item;
}

function render() {
  if (!report) return;
  const query = search.value.trim().toLowerCase();
  const matches = report.papers.filter(paper =>
    [paper.title, ...paper.authors].some(value => value.toLowerCase().includes(query)));
  list.replaceChildren(...matches.map(paperRow));
  if (!report.papers.length) {
    status.textContent = selection === 0 ? "最近四周暂无新增论文。" : "本周暂无新增论文，可切换到「最近四周」查看。";
    return;
  }
  status.textContent = query ? `匹配 ${matches.length} / ${report.papers.length} 篇` : `${matches.length} 篇候选论文`;
}

async function fetchReport(file) {
  const response = await fetch(feed + file, { cache: "no-cache", signal: AbortSignal.timeout(10000) });
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  const issue = await response.json();
  if (!isoDate.test(issue?.week_start) || !isoDate.test(issue.week_end) || !Array.isArray(issue.papers) ||
      !issue.papers.every(paper => (arxivId.test(paper?.id) || doiId.test(paper?.id) || neuripsId.test(paper?.id)) &&
        typeof paper.title === "string" && Array.isArray(paper.authors) &&
        paper.authors.every(author => typeof author === "string"))) {
    throw new Error("Invalid paper issue");
  }
  return issue;
}

async function show(index = null) {
  const current = ++request;
  selection = index;
  report = null;
  list.replaceChildren();
  dateLabel.textContent = "";
  retry.hidden = true;
  status.textContent = "正在加载论文…";
  try {
    if (!month) {
      const first = await fetchReport("month.json");
      if (!Array.isArray(first.weeks) || !first.weeks.every(week => isoDate.test(week))) {
        throw new Error("Invalid archive dates");
      }
      month = first;
      period.replaceChildren(new Option("最近四周", ""), ...month.weeks.map(week => new Option(`${week} 当周`, week)));
    }
    index ??= month.weeks.length ? 1 : 0;
    selection = index;
    period.selectedIndex = index;
    newer.disabled = index === 0;
    older.disabled = index >= month.weeks.length;
    controls.hidden = false;
    const issue = index === 0 ? month : await fetchReport(`${month.weeks[index - 1]}.json`);
    if (current !== request) return;
    report = issue;
    dateLabel.textContent = `${issue.week_start} — ${issue.week_end} UTC`;
    render();
  } catch {
    if (current !== request) return;
    status.textContent = "暂时无法加载论文，请重试。";
    retry.hidden = false;
  }
}

period.addEventListener("change", () => show(period.selectedIndex));
older.addEventListener("click", () => show(selection + 1));
newer.addEventListener("click", () => show(selection - 1));
search.addEventListener("input", render);
retry.addEventListener("click", () => show(selection));
show();
