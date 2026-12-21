# Agentic Rec 论文库与周报

[浏览论文库](https://eren0722.github.io/RecAct/library.html) · [GitHub 分类索引](library.md) · [阅读周报](https://eren0722.github.io/RecAct/#weekly) · [周报归档](https://github.com/Eren0722/RecAct/tree/weekly-papers/papers/weekly)

论文库持续收录历史代表作和新论文。按 [Lin 等人综述第 7 页图 3](https://arxiv.org/pdf/2607.04433v1#page=7) 的 §3–§6 查询，支持按方向、名称、年份和作者代码筛选。周报负责展示每周新增，可查过往期数。

## 维护论文库

- **查来源**。以综述正文、图 3 和参考文献回查历史工作。每周结合 arXiv、论文相关工作、RecSys／SIGIR／KDD／The Web Conference／CIKM 正式议程、ACL Anthology、OpenReview，以及 ACM TOIS 等期刊目录或出版方页面。只有推荐任务中实质的 Agent 机制、相应的模拟器或评测进入主索引。RSI 与 Agentic GR 另有专题标签。原图中的背景资料见[综述原表](../docs/research/survey-taxonomy.md)和[全部参考文献](../docs/research/survey-bibliography.md)。
- **核对版本**。正式期刊或会议版本与首发 arXiv 合并在同一行。用论文正文、作者主页或项目发布页确认代码归属，且核对内容可公开访问。只有数据或基准资产时单独标注；缺列表示暂无已核实入口。
- **发 PR**。编辑 [catalog.tsv](catalog.tsv)，用下列命令更新网页和 Markdown 索引。每周审阅后，把收录的新论文和已知论文的新版本一并提交 PR。每篇只登记一次，方向可以多选。现有分支保护负责合并审核。

```bash
python tools/build_paper_library.py
python tools/build_paper_library.py --check
```

`preprint` 填无版本号的 arXiv ID。正式出版可填 `doi:`、`acl:` 或 HTTPS 地址，作者资源可填 `gh:` 或 HTTPS 地址。方向键和标签见[生成器](../tools/build_paper_library.py)。可对照[作者团队的 EMNLP 综述](https://aclanthology.org/2025.findings-emnlp.620/)和[期刊综述](https://www.sciencedirect.com/science/article/pii/S0306457326005546)补查遗漏，分类仍以 Lin 等人的综述为准。

## 周报与归档

每周一 09:16（北京时间），[GitHub Actions](../.github/workflows/weekly-papers.yml) 筛选上一完整 UTC 周的 arXiv 记录，合并[已核实的正式出版记录和人工补录](publisher-papers.json)。标题和摘要须同时匹配推荐任务与 Agent 机制。人工核对后已入库的预印本也可按相同 arXiv ID 匹配，避免摘要用词不同造成遗漏。

按作品最早可核实的公开日归档。比较 arXiv v1、OpenReview [首次公开日 odate](https://docs.openreview.net/getting-started/frequently-asked-questions/how-do-i-locate-the-date-a-submission-is-made-public) 和出版方的在线发表日。公开评审记录与正式录用分别核实。后续版本和新增作者代码只更新[长期论文库](library.md)。

若完整摘要或同一基准已先行公开，在[论文索引](../docs/research/agentic-rec-papers.md)保留首发证据，区分报告、基准发布与正式出版。检索遗漏的已核实预印本可用 v1 日期补录。若会议先公开、随后才有预印本，在 `publisher-papers.json` 中沿用无版本号的 arXiv ID，并填入较早的公开日期。仅有 DOI 的作品使用 DOI，只有 NeurIPS 官方海报的作品使用 `neurips:年份:海报号`。补录后用 `--refresh-month` 检查跨周去重。核验记录见[论文索引](../docs/research/agentic-rec-papers.md)。

周报以 Markdown 和 JSON 保存到 `weekly-papers` 分支的 `papers/weekly/`。门户默认显示上一完整周，可切换到四周汇总或更早归档。程序检查最近八周，补齐缺失的周报。Actions 生成 README 更新分支，仓库允许工作流创建 PR 时会自动提交，否则在运行摘要提供创建 PR 的链接。失败的检索不会覆盖线上报告。

作者代码来自 arXiv 明确提供的实现地址，或维护者登记的 [作者实现清单](author-code.json)。GitHub 地址填字符串，程序检查仓库是否公开且有内容。论文明确给出的匿名 4open 仓库需登记 `url` 和已核实的源码相对路径 `file`。周报直接检查该文件，失效时隐藏入口。

## 本地预览与补录

从仓库根目录运行以下命令，结果写到本地忽略目录。

```bash
python tools/update_weekly_papers.py --output-dir outputs/weekly-papers
```

可加 `--week YYYY-MM-DD` 补录一个已结束的周，日期应为周一。筛选规则更新后，可加 `--refresh-month` 复查四周。维护者也可在 [Weekly papers workflow](https://github.com/Eren0722/RecAct/actions/workflows/weekly-papers.yml) 手动执行。
