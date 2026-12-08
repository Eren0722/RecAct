# Agentic Rec 每周论文

[阅读周报](https://eren0722.github.io/RecAct/#weekly) · [历史归档](https://github.com/Eren0722/RecAct/tree/weekly-papers/papers/weekly) · [人工选读](../docs/research/agentic-rec-papers.md)

每周一 09:16（北京时间），[GitHub Actions](../.github/workflows/weekly-papers.yml) 从 arXiv 的公开元数据中筛选上一完整周首次提交的论文，并合并[已核对的正式出版条目](publisher-papers.json)。预印本按 UTC 提交日归档，正式论文按出版方标注的在线发表日归档。推荐任务与 Agent 机制都匹配才进入候选。会议信息、窗口外的相关工作和作者代码核验见[论文索引](../docs/research/agentic-rec-papers.md)。

周报以 Markdown 和 JSON 保存到 `weekly-papers` 分支的 `papers/weekly/`。门户默认读取最近四个完整周的 `month.json`，可切换到归档中的任意一周。程序检查最近八周，补齐缺失的周报。Actions 生成 README 更新分支，仓库允许工作流创建 PR 时会自动提交，否则在运行摘要提供创建 PR 的链接。README 更新经现有审核流程合并。失败的检索不会覆盖线上报告。

作者代码来自 arXiv 明确提供的实现地址，或维护者登记的 [作者实现清单](author-code.json)。程序会检查对应的 GitHub 仓库是否公开且有内容。

## 本地预览与补录

从仓库根目录运行以下命令，结果写到本地忽略目录。

```bash
python tools/update_weekly_papers.py --output-dir outputs/weekly-papers
```

可加 `--week YYYY-MM-DD` 补录一个已结束的周，日期应为周一。筛选规则更新后，可加 `--refresh-month` 复查四周。维护者也可在 [Weekly papers workflow](https://github.com/Eren0722/RecAct/actions/workflows/weekly-papers.yml) 手动执行。
