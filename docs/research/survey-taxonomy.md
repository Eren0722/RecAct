# 综述分类表

[文档首页](../README.md)

选题先看 [§2.3 双轴分类](https://arxiv.org/html/2607.04433v1#S2.SS3)。宏观角色分为辅助已有推荐器、由 Agent 主导推荐、用 Agent 做模拟。自治程度说明系统能自主做哪些决策。

下方保留原表 3、4、5 的分类行及全部代表工作。工作名称以原表为准，带“代码”或“基准数据”的链接已找到公开入口。其余条目链接论文页或原文参考项。

[完整参考文献](survey-bibliography.md) · [综述之后的论文](agentic-rec-papers.md#综述之后的论文)

## 表 3 · 推荐辅助

[查看综述原表 3](https://arxiv.org/html/2607.04433v1#S3.T3)

原表的能力描述也按三类区分。检索增强强调按需补充上下文，典型流程较固定。工具驱动支持主动调用和多轮调整。规划辅助强调拆解目标、编排工具及基于结果更新计划。

| 类别 | 维度 | 子类 | 代表工作 |
|---|---|---|---|
| Retrieval-Augmented Assistance | Functional Role (Why retrieval is invoked) | Preference Grounding | [RAH](https://arxiv.org/html/2607.04433v1#bib.bib82)、[iAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent) |
| Retrieval-Augmented Assistance | Functional Role (Why retrieval is invoked) | Item Grounding | [AgentCF](https://arxiv.org/abs/2310.09233) · [代码](https://github.com/leoleojie/AgentCF-WWW)、[AgentCF++](https://arxiv.org/abs/2502.13843) · [代码](https://github.com/jhliu0807/AgentCF-plus) |
| Retrieval-Augmented Assistance | Functional Role (Why retrieval is invoked) | Context Expansion | [ARAG](https://arxiv.org/abs/2506.21931)、[iAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent) |
| Retrieval-Augmented Assistance | Retrieved Content (What is retrieved) | User Information | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[RAH](https://arxiv.org/html/2607.04433v1#bib.bib82)、[RecMind](https://aclanthology.org/2024.findings-naacl.271/)、[ARAG](https://arxiv.org/abs/2506.21931)、[AgentCF](https://arxiv.org/abs/2310.09233) · [代码](https://github.com/leoleojie/AgentCF-WWW)、[AgentDR](https://arxiv.org/abs/2510.05598) |
| Retrieval-Augmented Assistance | Retrieved Content (What is retrieved) | Item Semantics | [AgentCF](https://arxiv.org/abs/2310.09233) · [代码](https://github.com/leoleojie/AgentCF-WWW)、[AgentCF++](https://arxiv.org/abs/2502.13843) · [代码](https://github.com/jhliu0807/AgentCF-plus) |
| Retrieval-Augmented Assistance | Retrieved Content (What is retrieved) | Auxiliary Knowledge | [ARAG](https://arxiv.org/abs/2506.21931)、[iAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent) |
| Retrieval-Augmented Assistance | Retrieval Flows (How retrieval is sequenced) | Coarse-to-Fine | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[ARAG](https://arxiv.org/abs/2506.21931) |
| Retrieval-Augmented Assistance | Retrieval Flows (How retrieval is sequenced) | Iterative with Reflection | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[iAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent) |
| Retrieval-Augmented Assistance | Retrieval Flows (How retrieval is sequenced) | Multi-source Fusion | [AgentCF](https://arxiv.org/abs/2310.09233) · [代码](https://github.com/leoleojie/AgentCF-WWW)、[AgentCF++](https://arxiv.org/abs/2502.13843) · [代码](https://github.com/jhliu0807/AgentCF-plus) |
| Tool-Driven Assistance | Tool Taxonomy (What tools are used) | RecTools | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) · [代码](https://github.com/Go0day/ToolRec-Code) |
| Tool-Driven Assistance | Tool Taxonomy (What tools are used) | External Info Tools | [iAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent)、[RecMind](https://aclanthology.org/2024.findings-naacl.271/) |
| Tool-Driven Assistance | Tool Taxonomy (What tools are used) | Attribute-oriented Tools | [ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) · [代码](https://github.com/Go0day/ToolRec-Code) |
| Tool-Driven Assistance | Tool Taxonomy (What tools are used) | Multimodal Tools | [HuggingGPT](https://arxiv.org/abs/2303.17580) · [代码](https://github.com/microsoft/JARVIS)、[Toolformer](https://arxiv.org/abs/2302.04761) |
| Planning as Assistance | Interaction Planning | Reflective Plan Revision | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent) |
| Planning as Assistance | Interaction Planning | Expectation-driven Steering | [ECPO](https://aclanthology.org/2025.findings-acl.307/) · [代码](https://github.com/XueyangFeng/ECPO) |
| Planning as Assistance | Representation Planning | Semantic Enrichment | [AgentCF](https://arxiv.org/abs/2310.09233) · [代码](https://github.com/leoleojie/AgentCF-WWW) |
| Planning as Assistance | Representation Planning | Cross-domain Transfer | [AgentCF++](https://arxiv.org/abs/2502.13843) · [代码](https://github.com/jhliu0807/AgentCF-plus) |
| Planning as Assistance | Ranking/Reranking Planning | Reasoning-driven Reranking | [Intelligent Agent](https://arxiv.org/html/2607.04433v1#bib.bib87) |
| Planning as Assistance | Ranking/Reranking Planning | Reflective Learning | [Re2LLM](https://arxiv.org/abs/2403.16427) · [代码](https://github.com/wang1351/Re2LLM)、[MoRE](https://doi.org/10.1145/3705328.3748055) · [代码](https://github.com/E-qin/MoRE-Rec)、[SRLF](https://arxiv.org/html/2607.04433v1#bib.bib124)、[DRDT](https://arxiv.org/html/2607.04433v1#bib.bib118) |

## 表 4 · 记忆机制

[查看综述原表 4](https://arxiv.org/html/2607.04433v1#S4.T4)

原表将记忆与长期上下文、多轮互动和持续适应联系起来。

| 类型 | 代表工作 |
|---|---|
| Working Memory | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) · [代码](https://github.com/Go0day/ToolRec-Code)、[AgentRecBench](https://arxiv.org/abs/2505.19623) · [基准数据](https://huggingface.co/datasets/SGJQovo/AgentRecBench)、[InstructAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent)、[AgentDR](https://arxiv.org/abs/2510.05598)、[RuleAgent](https://arxiv.org/abs/2503.23374)、[PUMA](https://arxiv.org/abs/2410.17236) · [代码](https://github.com/HongruCai/PersonalWAB)、[VibeMus](https://arxiv.org/html/2607.04433v1#bib.bib114)、[Sunnie](https://arxiv.org/html/2607.04433v1#bib.bib149) |
| Episodic Memory | [PUMA](https://arxiv.org/abs/2410.17236) · [代码](https://github.com/HongruCai/PersonalWAB) |
| Semantic Memory | [RecMind](https://aclanthology.org/2024.findings-naacl.271/)、[AFL](https://arxiv.org/abs/2410.20027) · [代码](https://github.com/Lanyu0303/AFL)、[RecAI](https://arxiv.org/abs/2403.06465) · [代码](https://github.com/microsoft/RecAI)、[InstructAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent)、[AgentDR](https://arxiv.org/abs/2510.05598)、[MemRec](https://aclanthology.org/2026.acl-long.2061/) · [代码](https://github.com/rutgerswiselab/memrec) |

## 表 5 · 工作流控制

[查看综述原表 5](https://arxiv.org/html/2607.04433v1#S4.T5)

原表强调控制器可以支持主动与被动行动、多轮交互，并随反馈更新。

| 类型 | 代表工作 |
|---|---|
| ReAct | [RecMind](https://aclanthology.org/2024.findings-naacl.271/)、[ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) · [代码](https://github.com/Go0day/ToolRec-Code)、[AgentRecBench](https://arxiv.org/abs/2505.19623) · [基准数据](https://huggingface.co/datasets/SGJQovo/AgentRecBench)、[PUMA](https://arxiv.org/abs/2410.17236) · [代码](https://github.com/HongruCai/PersonalWAB)、[WeMusic-Agent](https://arxiv.org/html/2607.04433v1#bib.bib112) |
| Plan-then-Execute | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[AFL](https://arxiv.org/abs/2410.20027) · [代码](https://github.com/Lanyu0303/AFL)、[RecAI](https://arxiv.org/abs/2403.06465) · [代码](https://github.com/microsoft/RecAI)、[AgentRecBench](https://arxiv.org/abs/2505.19623) · [基准数据](https://huggingface.co/datasets/SGJQovo/AgentRecBench)、[InstructAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent)、[CogRec](https://arxiv.org/html/2607.04433v1#bib.bib111)、[ScienceDB AI](https://arxiv.org/html/2607.04433v1#bib.bib109)、[AMEM4Rec](https://arxiv.org/abs/2602.08837) |
| Reflex | [AgentRecBench](https://arxiv.org/abs/2505.19623) · [基准数据](https://huggingface.co/datasets/SGJQovo/AgentRecBench)、[AgentDR](https://arxiv.org/abs/2510.05598)、[RuleAgent](https://arxiv.org/abs/2503.23374) |

## 其余原表

- [表 1 · 推荐系统范式比较](https://arxiv.org/html/2607.04433v1#S1.T1)
- [表 2 · 与其他综述比较](https://arxiv.org/html/2607.04433v1#S1.T2)
- [表 6 · 评价矩阵](https://arxiv.org/html/2607.04433v1#S6.T6)
- [表 7 · 评价最低报告要求](https://arxiv.org/html/2607.04433v1#S6.T7)
