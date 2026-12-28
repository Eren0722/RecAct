# 推荐系统自改进（RSI）

[文档首页](../README.md)

更新于 2026 年 12 月 28 日。专题收录 Agent 根据实验反馈迭代推荐代码、训练方案或改进流程的研究，以及用于评价这些闭环的基准。沿用 [Lin 等人综述 §3.3](https://arxiv.org/html/2607.04433v1#S3.SS3) 中 Agent 辅助推荐的视角。这里关注跨轮开发，推理阶段的寻证和工具调用见 [Agentic Rec / GR 专题](agentic-gr-reading.md)。

[Self-Evolving Recommender Systems: A Survey and an Evaluation Audit](https://shangliy.github.io/recforge/survey/) 专门审查了 27 个配置、代码和组件层面的自演化闭环。其[作者维护的论文与代码清单](https://github.com/shangliy/Awesome-Self-Evolving-RecSys)适合继续追踪。下面的代码状态以本次核查为准，公开仓库的存在只代表能查阅实现。

## 方法与基准

| 首发 | 工作 | 改进对象与验证信号 | 作者代码 |
|---|---|---|---|
| 2026-02 | [Self-EvolveRec](https://arxiv.org/abs/2602.12612) · [早期版本](https://openreview.net/forum?id=KCcpSuocz0) · [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153076) | 同时演化推荐模型代码与诊断工具。结合验证排名、模拟用户的定性反馈和模型诊断。重点看方向性反馈相对单一标量的作用。 | [实现](https://github.com/Sein-Kim/self_evolverec) |
| 2026-06 | [EvoRec: Self-Evolving Agentic Recommender Systems](https://arxiv.org/abs/2606.28368) | 模型按轮修改，Skill Evolver 定期从实验记忆提炼可复用方法。分别考察推荐指标和技能库本身的贡献。 | 未核实 |
| 2026-07 | [RecHarness](https://arxiv.org/abs/2607.29241) | Bandit 选择架构、目标或训练策略等改动方向，LLM 提出代码修改，以验证排名反馈更新选择。 | [实现](https://github.com/6lyc/RecHarness) |
| 2026-09 | [EvoSkillRec](https://arxiv.org/abs/2609.34552) | 将模型表达为可重组的神经模块，由 Agent 组合或生成模块，以验证指标筛选并为后续轮次保留可复用模块。 | [实现](https://github.com/Xiaopengli1/EvoSkill-Rec) |
| 2026-09 | [AutoResearch at Production Scale](https://arxiv.org/abs/2609.30541) · [作者机构页面](https://www.amazon.science/publications/autoresearch-at-production-scale-failure-modes-and-a-multi-agent-framework) | 在图书推荐中，多个 Agent 修改表征模型的训练脚本。借助跨轮实验记录，识别反复失败的搜索方向并调整计划。 | 未核实 |
| 2026-10 | [TGR-EvoDAG](https://arxiv.org/abs/2610.32326) | 按阶段演化生成式推荐的商品 tokenizer、骨干与训练目标。用 DAG 保存和合并实验分支，论文报告了公开数据实验和腾讯线上 A/B。 | 未核实 |
| 2026-10 | [AutoRSE](https://arxiv.org/abs/2610.37228) | 在六个推荐任务评估推荐工程 Agent。结合实验轨迹区分训练配置、工程实现和算法改动各自的作用。 | [基准与评估代码](https://github.com/Ray-Tiann/AutoRSE) |
| 2026-10 | [RecRSI / Try Before You Evolve](https://arxiv.org/abs/2610.39352) | 对同一轮多项代码改动做短训，用探针用户的全量排名 NDCG@10 决定哪项值得完整重训，再用另一组用户决定是否保留。 | 未核实 |
| 2026-11 | [DualEvolve](https://arxiv.org/abs/2611.04439) | 内层用推荐指标改模型和训练代码，外层用执行轨迹与实验过程分数修订 Agent 的编排规则和技能。 | 论文列出的 GitHub 地址当前无法公开访问 |
| 2026-11 | [RECTHRY](https://arxiv.org/abs/2612.16576) · [AutoMLR Workshop](https://openreview.net/forum?id=91mjHN3kDp) | 保存瓶颈假设、修改思路和具体实现。实验失败时，区分假设有误和某次实现效果差。 | 未核实 |
| 2026-12 | [NOVA-AutoResearch](https://arxiv.org/abs/2612.08441) | 只看推荐模型优化实验。多个 Agent 共享实验记录，依据成败修订研究策略，考察固定预算下并行探索和深入验证的取舍。 | 未核实 |
| 2026-12 | [EvoDRL](https://arxiv.org/abs/2612.24603) | 只收录推荐实验中的策略迭代。外层根据稀疏反馈改写和筛选决策策略，后续蒸馏与强化学习负责训练部署模型。比较时需分开考察策略改进和学生模型训练的贡献。 | 未核实 |
| 2026-12 | [Tare](https://arxiv.org/abs/2612.31572) · [AutoR² 录用名单](https://autor2-workshop.github.io/WSDM2027/papers.html) | 把 Agent 搜索的试验次数和基线的调参次数放在一起核算，用参考曲线估计搜索投入不等对指标差距的影响。 | 未核实 |

11 月的 [EvoRec: Dynamic Reflection Trees](https://arxiv.org/abs/2611.01977) 与上表 6 月的 EvoRec 是不同工作。它研究推荐 Agent 的反思修复和策略积累，参见 [主索引](agentic-rec-papers.md#综述之后的论文)。

## 工业系统

| 工作 | 可以从中核对什么 |
|---|---|
| [Google / YouTube Self-Evolving Recommendation System](https://research.google/pubs/self-evolving-recommendation-system-end-to-end-autonomous-model-optimization-with-llm-agents/) · [RecSys 2026](https://doi.org/10.1145/3773078.3831919) | 从提出模型改动、离线训练验证到线上部署的完整流程。 |
| [AgentX](https://arxiv.org/html/2606.26859v2#S7) | 工业推荐的研发闭环和 Agent 编排改进。用相同历史任务配对回放新旧子 Agent 规则，单独衡量流程改动。 |
| [RecEvolve](https://arxiv.org/html/2609.01622v1#S5.SS2) · [RecSys 2026](https://doi.org/10.1145/3773078.3831898) | 双塔召回的真实迭代案例。作者还记录了缩小 batch 减少批内负例、抬高代理指标的失败案例，说明为什么要固定评价协议。 |
| [MLE Agents](https://arxiv.org/abs/2611.23910) · [AutoMLR Workshop](https://openreview.net/forum?id=b2UcmSJTPK) | 将排序模型改动转成可并行的训练实验，按实验反馈决定下一轮要改的组件。 |
| [Weight Coding](https://arxiv.org/abs/2611.29613) | 直接提出局部权重修改，用缓存加快前向评估，验证组合改动能否改善工业推荐效果。 |
| [Auto-RecSys](https://arxiv.org/abs/2609.10922) | 追踪长训练任务中的并行探索，区分研究假设、训练失败和可复用的执行经验。 |
| [Regional Sandbox](https://arxiv.org/abs/2612.30146) | 在相同数据量下比较整地区取样与随机采样，检查低成本试验能否预测生产环境中的改进方向。 |

## 组会选题与实验对照

| 问题 | 先读 | 首轮对照 |
|---|---|---|
| 诊断能否指导有效改动？ | Self-EvolveRec | 同一提议模型与预算下，对比“只给标量”与“标量加诊断”。用固定留出排名评估最终改动。 |
| 如何把算力留给值得重训的候选？ | RecRSI、RecHarness | 同一批候选下比较随机选、短训排名选与既定选择规则，合计短训、评测和失败的成本。 |
| 改进经验能否迁移？ | EvoRec、DualEvolve | 冻结改进后的策略，在新数据集或新骨干上与初始改进器做同预算比较。 |
| 生成式推荐哪些模块值得联动改？ | TGR-EvoDAG | 固定数据划分和全目录评价，分别测单模块改动与组合改动，并记录每条分支成本。 |

实验报告分别记录探索时的验证指标、冻结后独立留出的推荐指标和总预算。注明全目录排名或采样排名、失败试验数及是否用了模拟或线上反馈。推荐器指标上升与改进流程可迁移需要各自的证据。
