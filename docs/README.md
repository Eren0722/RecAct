# RecAct 文档

[项目首页](../README.md) · [研究门户](https://eren0722.github.io/RecAct/) · [贡献指南](../CONTRIBUTING.md)

## 开发与协作

| 我想做什么 | 从哪里开始 |
|---|---|
| 安装环境、下载数据、运行 T5-SID 或接入 Agent | [开发指南](guides/getting-started.md) |
| 选题、登记负责人和首轮对照 | [研究分工](../CONTRIBUTING.md#研究分工) |
| 核对数据划分、文件格式、模型资产和评测规则 | [数据与评测约定](reference/protocol.md) |
| 查已发表的参考指标 | [论文参考成绩](reference/paper-results.md) |

## 论文与公开代码

| 我想查什么 | 从哪里开始 |
|---|---|
| 按综述原图找历史与近期论文 | [网页筛选](https://eren0722.github.io/RecAct/library.html) · [GitHub 论文库](../papers/library.md) |
| 跟进每周新增 | [周报与归档](../papers/README.md) |
| 查综述原表和全部参考文献 | [综述分类表](research/survey-taxonomy.md) · [完整参考文献](research/survey-bibliography.md) |
| 查看选题和作者公开实现 | [第 7 页项目索引](research/survey-page7-projects.md) · [人工选读](research/agentic-rec-papers.md) |
| 看推理时的证据获取、工具使用与 SID 生成 | [Agentic Rec / GR 专题](research/agentic-gr-reading.md) |
| 看推荐系统的诊断、代码演化和改进预算 | [推荐系统自改进（RSI）](research/recommender-rsi.md) |

## 仓库目录

| 路径 | 用途 |
|---|---|
| [`src/recact/`](../src/recact/) | 数据准备、T5-SID 推理、排名输出与共享评测 |
| [`configs/`](../configs/) | 数据集、模型和实验配置 |
| [`tools/`](../tools/) | 环境安装与本地检查 |
| [`tests/`](../tests/) | 单元测试与合成样例 |
| [`papers/`](../papers/) | 论文目录、分类索引与周报说明 |
| [`docs/`](.) | `guides/` 放开发指南，`reference/` 放协议与参考指标，`research/` 放综述和论文专题 |
| [`licenses/`](../licenses/) | 第三方许可证 |

下载缓存、处理后的数据和运行产物按各自配置放到本地的 `data/` 和 `runs/`。
