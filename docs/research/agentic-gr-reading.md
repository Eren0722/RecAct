# Agentic Rec 与 Agentic GR 专题阅读

[文档首页](../README.md)

与[综述第 7 页项目索引](survey-page7-projects.md)配套。Agentic GR 条目要求原文展示推理时的模型决策，该决策控制实质工具访问或推荐路径，并参与基于语义 ID（SID）的生成式推荐。代码列链接已核实的公开作者资源。

## Agentic Rec · 记忆、工具和行动

| 论文 | 读什么 | 作者代码 |
|---|---|---|
| [MemRec](https://aclanthology.org/2026.acl-long.2061/) | 协同记忆图怎样把其他用户的行为变成当前排序的证据。 | [MemRec](https://github.com/rutgerswiselab/memrec) |
| [AgentCF](https://arxiv.org/abs/2310.09233) · [AgentCF++](https://arxiv.org/abs/2502.13843) | 用户、商品与兴趣组记忆如何读写和共享。 | [AgentCF](https://github.com/leoleojie/AgentCF-WWW) · [AgentCF++](https://github.com/jhliu0807/AgentCF-plus) |
| [AMEM4Rec](https://arxiv.org/abs/2602.08837) | 利用跨用户相似性更新推荐 Agent 的历史记忆。 | 未核实 |
| [CoVeMem](https://arxiv.org/abs/2608.26895) | 用候选检索协同向量记忆，再以软 token 条件化排序。 | 未核实 |
| [RRCM](https://arxiv.org/abs/2605.07129) | 对比直接推荐、读取协同行为、读取商品元数据，观察何时继续取证。 | 未核实 |
| [InteRecAgent](https://doi.org/10.1145/3731446) · [ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) | 推荐器和属性检索如何变成可编排工具。 | [InteRecAgent](https://github.com/microsoft/RecAI/tree/main/InteRecAgent) · [ToolRec](https://github.com/Go0day/ToolRec-Code) |
| [RecMind](https://aclanthology.org/2024.findings-naacl.271/) · [ChainRec](https://arxiv.org/abs/2602.10490) · [RecThinker](https://arxiv.org/abs/2603.09843) | 比较复用推理路径、选择工具链、针对信息缺口主动取证。 | 未核实 |
| [AgenticRec](https://aclanthology.org/2026.findings-emnlp.234/) | 工具轨迹如何与隐式反馈和排序偏好对齐。 | [论文作者的匿名代码](https://anonymous.4open.science/r/AgenticRec-FB16) |
| [ReasonRec](https://aclanthology.org/2026.findings-acl.391/) · [AgentMMRec](https://arxiv.org/abs/2608.29410) | 前者从多模态观察决定何时委派轻量推荐器，后者将多模态知识写入可复用记忆。 | 未核实 |

## Agentic GR

| 论文 | Agent 在推理时决定什么 | 如何影响 SID 推荐 | 作者代码 |
|---|---|---|---|
| [AGR](https://arxiv.org/abs/2610.26831) | 根据请求与已生成的 SID 前缀，决定是否查询以及查询哪类特征。 | 工具回执进入当前解码路径，改变后续 SID token 的生成。 | 未核实 |
| [TwiSTAR](https://arxiv.org/abs/2605.11553) | 规划器针对当前用户序列调度快速 SID 检索、候选排序或慢速推理推荐。 | 行动改变本次请求使用的推荐路径。 | 未核实 |

交叉阅读 [AGR 附录 D](https://arxiv.org/html/2610.26831v1#A4) 和 [TwiSTAR §2.2](https://arxiv.org/html/2605.11553v1#S2.SS2)。AGR 引用的 ChainRec 按工具链路由和停止，见上面的 Agentic Rec 部分。
