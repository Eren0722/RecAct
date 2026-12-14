<div align="center">

<img src="docs/site/favicon.png" width="56" height="56" alt="">

<h1>RecAct</h1>

<p>面向 Agentic Recommendation 的开源研究框架</p>

**[Agentic Rec 论文库](papers/library.md) · [网页筛选](https://eren0722.github.io/RecAct/library.html) · [每周新增](https://eren0722.github.io/RecAct/#weekly) · [文档导航](docs/README.md) · [参与贡献](CONTRIBUTING.md)**

</div>

RecAct 提供统一的数据、生成式推荐基线和评测接口，用来检验一个具体问题：**Agent 主动查到的证据，能不能让推荐更好？**

## 核心功能

- **从官方数据开始** · 自动下载 Amazon Reviews 2023 的指定品类，校验缓存，按固定划分准备实验数据。 [数据准备](docs/guides/getting-started.md#首批数据集)
- **复用 T5-SID 基线** · 编码用户历史，在商品目录约束下逐码生成合法的语义 ID，再映射为商品排序。 [基线架构与运行方式](docs/guides/getting-started.md#t5-sid-生成式推荐基线)
- **在同一批请求上评测 Agent** · 接入新方法的排序输出，与冻结基线配对比较 NDCG、Recall，以及找回和丢失的命中。 [数据与评测约定](docs/reference/protocol.md)
- **按方向查论文和实现** · 依照综述原文收录历史代表作、正式出版、新预印本及作者代码。 [论文库](papers/library.md) · [周报与归档](papers/README.md)

例如，当两个商品的排名接近时，Agent 可以先查配件是否兼容用户已有的设备，再依据查到的事实调整排序。用同一批请求比较固定方案和主动查询方案，就能看到它找回了哪些命中、又丢掉了哪些原有命中。

## 论文周报 · 近四周新增

<!-- weekly-papers:start -->

**2026-11-16 至 2026-12-13（UTC）**

- [CHARMED: Coordinating Harnesses and Agentic Retrieval for Medication Recommendation](https://arxiv.org/abs/2612.17860)
- [R3Coach: Reconstruction, Recommendation, and Responsive Guidance for In-situ XR Fitness Training](https://arxiv.org/abs/2612.17565)
- [EvoUSR: Self-Evolving Expert Teachers for Low-Resource User Simulation in Recommender Systems](https://arxiv.org/abs/2612.13269) · [作者代码](https://github.com/chenghaoYang/evousr)
- [Callboard: Agent-Assisted Venue Recommendation, Publication Planning and Deadline Tracking](https://arxiv.org/abs/2612.11364) · [作者代码](https://github.com/fabian-lu/callboard)
- [AgentCR: Self-Improving Agentic Recommendation by Evolving Decision Competence](https://arxiv.org/abs/2612.11277) · [作者代码](https://github.com/llm-ml/AgentCR)
- [A Self-Evolving Swarm of AI Researchers for Open-Ended Optimization](https://arxiv.org/abs/2612.08441)
- [MARPA: A Multi-Agent Large Language Model Framework Grounding Personalised Physical Activity Recommendations in Temporal Wearable Data](https://arxiv.org/abs/2612.04820)
- [DealAgent: an agentic AI framework for deal optimization in recommender systems](https://doi.org/10.1038/s41598-026-82871-2) · Scientific Reports · 在线发表
- [Agent-R: Making More Evidence Matter in Agentic Multi-Path Recommendation](https://arxiv.org/abs/2612.01134) · [作者代码](https://github.com/llm-ml/Agent-R)
- [ANTIDOTE: A Defense Harness for Retrieval Diversification and Evidence Consolidation in Agentic Recommender Systems](https://arxiv.org/abs/2611.40294)
- [CRAFTS: Candidate-Ranking Agent with Feedback-Refined Transferable Skills](https://arxiv.org/abs/2611.39730) · [作者代码](https://github.com/ooYooYoo/CRAFTS_code)
- [WeightRec: Evolving Sequential Recommenders with LLM-Guided Weight Edits](https://arxiv.org/abs/2611.36398)
- [Experience-Driven Online Learning for Agentic Recommender Systems](https://arxiv.org/abs/2611.36008)
- [Agentic Waterfall: An Intent-Driven Information Discovery Framework for Reclaiming User Control in the Attention Economy](https://arxiv.org/abs/2611.34407) · [作者代码](https://github.com/XiaoLuoLYG/Agentic-Waterfall)
- [Weight Coding: Evolving Web-Scale Recommenders through Direct Weight Edits with LLM Agents](https://arxiv.org/abs/2611.29613)
- [MADRec: Reliable Multi-Agent Reasoning with Evidence-Grounded Debate for Recommendation](https://arxiv.org/abs/2611.28604)
- [ARES: How Reliable Are LLM User Simulators for Recommender A/B Testing?](https://neurips.cc/virtual/2026/poster/139784) · NeurIPS 2026 Evaluations and Datasets · OpenReview 首次公开 · [作者代码](https://github.com/neurips2026-ares-authors/ARES-Bench)
- [LLM-based Personalized Travel Planner](https://arxiv.org/abs/2611.25531) · [作者代码](https://github.com/nimashaklaa/TravelPlanner_Research)
- [Open-Ended Autonomous Model Research for Recommendation Systems](https://arxiv.org/abs/2612.16576) · NeurIPS 2026 AutoMLR Workshop · OpenReview 首次公开
- [CURE: Coupled User-Grouped Reinforcement Learning for Cross-Domain Recommendation with Non-Overlapping Users](https://arxiv.org/abs/2612.04785) · NeurIPS 2026 · OpenReview 首次公开 · [作者代码](https://github.com/cpark88/CURE)
- [MLE Agents: Autonomous ML Engineering in Large-scale Recommendation Systems](https://arxiv.org/abs/2611.23910) · NeurIPS 2026 AutoMLR Workshop · OpenReview 首次公开
- [GuardAgent: A Memory-Augmented Agentic Framework for Adaptive Detection of Adversarial Promotions in LLM-Based Recommendation](https://arxiv.org/abs/2611.22274)
- [Straight to the Product: What Online Retailers Miss When Shoppers Ask AI First](https://arxiv.org/abs/2611.20378)

<!-- weekly-papers:end -->

这里列出最近四个完整周首次公开的作品。已有预印本的正式版本和新增代码更新到[论文库](papers/library.md)，不重复计入周报。 [按周翻阅](https://eren0722.github.io/RecAct/#weekly) · [历史归档](https://github.com/Eren0722/RecAct/tree/weekly-papers/papers/weekly)

## 快速开始

在仓库根目录使用 Python 3.12+ 运行以下命令，创建项目环境并运行测试和合成评测。

```bash
python tools/setup_env.py
```

激活项目环境后，运行 `recact download amazon2023_video_games` 下载官方数据。 [环境、模型与 Agent 接入](docs/guides/getting-started.md) · [数据与评测约定](docs/reference/protocol.md)

## 研究入口

| 我想做什么 | 从哪里开始 |
|---|---|
| 跟进最新论文 | [每周论文简报](https://eren0722.github.io/RecAct/#weekly) · [自动归档](papers/README.md) |
| 根据综述选题、找公开实现 | [选题表](#选题分类) · [第 7 页项目索引](docs/research/survey-page7-projects.md) · [完整参考文献](docs/research/survey-bibliography.md) |
| 系统读一个方向 | [Agentic Rec / GR](docs/research/agentic-gr-reading.md) · [推荐系统自改进（RSI）](docs/research/recommender-rsi.md) |

## 选题分类

### 自治程度（LoA）

[![Lin 等人综述图 1：推荐系统的 L0–L6 自治程度](https://arxiv.org/html/2607.04433v1/LoA-V3.png)](https://arxiv.org/html/2607.04433v1#S1.F1)

图 1 原图。综述重点讨论 L2–L5。[原文图 1](https://arxiv.org/html/2607.04433v1#S1.F1)

### 研究方向分类树

<a href="docs/images/lin-et-al-2026-figure-3.png"><img src="docs/images/lin-et-al-2026-figure-3.png" alt="Lin 等人综述图 3：辅助推荐、Agent 主导推荐、Agent 模拟、评价与基准的完整分类树" width="540"></a>

图 3 原图，截取自 Lin 等人的综述。点击图片可放大。[原文 PDF 第 7 页](https://arxiv.org/pdf/2607.04433v1#page=7) · [按原图分类找公开代码](docs/research/survey-page7-projects.md)

### 入门论文与公开代码

首页按[综述的角色与自治程度](https://arxiv.org/html/2607.04433v1#S2.SS3)和表 3–5 整理。每行选列有公开代码的入门论文，全部分类行及代表作见[综述原表分类](docs/research/survey-taxonomy.md)。

| 综述出处 | 方向 | 细分方向 | 入门论文与公开代码 |
|---|---|---|---|
| 表 3 · 检索增强 | 检索用途 | 偏好依据、商品依据、上下文扩展 | [iAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent)、[AgentCF](https://arxiv.org/abs/2310.09233) · [代码](https://github.com/leoleojie/AgentCF-WWW) |
| 表 3 · 检索增强 | 检索内容 | 用户信息、商品语义、辅助知识 | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[AgentCF++](https://arxiv.org/abs/2502.13843) · [代码](https://github.com/jhliu0807/AgentCF-plus)、[iAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent) |
| 表 3 · 检索增强 | 检索流程 | 从粗到细、迭代反思、多来源融合 | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[iAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent)、[AgentCF++](https://arxiv.org/abs/2502.13843) · [代码](https://github.com/jhliu0807/AgentCF-plus) |
| 表 3 · 工具驱动 | 工具类型 | 推荐工具、外部信息、属性工具、多模态工具 | [ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) · [代码](https://github.com/Go0day/ToolRec-Code)、[iAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent)、[HuggingGPT](https://arxiv.org/abs/2303.17580) · [代码](https://github.com/microsoft/JARVIS) |
| 表 3 · 规划辅助 | 交互规划 | 反思修订计划、按用户预期调整 | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[ECPO](https://aclanthology.org/2025.findings-acl.307/) · [代码](https://github.com/XueyangFeng/ECPO) |
| 表 3 · 规划辅助 | 表示规划 | 语义增强、跨域迁移 | [AgentCF](https://arxiv.org/abs/2310.09233) · [代码](https://github.com/leoleojie/AgentCF-WWW)、[AgentCF++](https://arxiv.org/abs/2502.13843) · [代码](https://github.com/jhliu0807/AgentCF-plus) |
| 表 3 · 规划辅助 | 排序规划 | 推理重排、反思学习 | [MoRE](https://doi.org/10.1145/3705328.3748055) · [代码](https://github.com/E-qin/MoRE-Rec)、[Re2LLM](https://arxiv.org/abs/2403.16427) · [代码](https://github.com/wang1351/Re2LLM) |
| 表 4 · 记忆 | 记忆类型 | 工作记忆、情节记忆、语义记忆 | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[PUMA](https://arxiv.org/abs/2410.17236) · [代码](https://github.com/HongruCai/PersonalWAB)、[MemRec](https://aclanthology.org/2026.acl-long.2061/) · [代码](https://github.com/rutgerswiselab/memrec) |
| 表 5 · 工作流 | 工作流类型 | ReAct、先规划后执行、反思 | [ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) · [代码](https://github.com/Go0day/ToolRec-Code)、[InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent) |
| §4.2–4.3 | Agent 主导推荐 | 单 Agent、多 Agent | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[MACRec](https://arxiv.org/abs/2402.15235) · [代码](https://github.com/wzf2000/MACRec) |
| §5.2 | Agent 模拟 | 数据合成、用户模拟、闭环环境 | [Agent4Rec](https://arxiv.org/abs/2310.10108) · [代码](https://github.com/LehengTHU/Agent4Rec)、[RecInter](https://aclanthology.org/2025.emnlp-main.956/) · [代码](https://github.com/jinsong8/RecInter) |

[综述全部参考文献](docs/research/survey-bibliography.md) · [综述之后的论文](docs/research/agentic-rec-papers.md#综述之后的论文) · [Agentic Rec / GR 专题](docs/research/agentic-gr-reading.md) · [推荐系统自改进（RSI）](docs/research/recommender-rsi.md) · [论文代码索引](docs/research/agentic-rec-papers.md#论文代码索引)

[课题分工](CONTRIBUTING.md#研究分工) · [论文参考成绩](docs/reference/paper-results.md) · [第三方许可](licenses/LATTE-MIT.txt)
