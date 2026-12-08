# 按综述第 7 页找公开代码

按 Lin 等人 [PDF 第 7 页图 3](https://arxiv.org/pdf/2607.04433v1#page=7) 的章节和分支组织。课题可先选角色，再选自治级别或方法，最后到 §6 找评测。

“图中项目”选列原图点名且已核验此处资源入口的工作。“补充对照”收录同方向的其他实现，包括综述之后的工作。代码、独立数据和基准目录分别标注。仅有参考实现的入口见[总索引](agentic-rec-papers.md#论文代码索引)。

资源核查于 2026 年 12 月 8 日完成。仓库及数据入口按条核验，外部项目未逐个运行。空白方向和“图中其他工作”可用于后续追踪作者资源。

[论文与代码总索引](agentic-rec-papers.md#论文代码索引) · [Agentic Rec / GR 专题](agentic-gr-reading.md) · [综述之后的论文](agentic-rec-papers.md#综述之后的论文) · [综述全部参考文献](survey-bibliography.md)

## §3 · Agent 辅助推荐

| 图中分支 | 研究内容 | 图中项目及公开资源 | 补充对照 | 图中其他工作 |
|---|---|---|---|---|
| L2 · 检索用途 | 补充偏好、商品事实或额外上下文 | [iAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent)、[ItemRAG](https://arxiv.org/abs/2511.15141) · [代码](https://github.com/kswoo97/ItemRAG) | — | RAH、RecByGen、ARAG、RETRO |
| L2 · 检索内容 | 用户信息、商品语义、辅助知识 | [AgentCF](https://arxiv.org/abs/2310.09233) · [代码](https://github.com/leoleojie/AgentCF-WWW)、[AgentCF++](https://arxiv.org/abs/2502.13843) · [代码](https://github.com/jhliu0807/AgentCF-plus)、[iAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent) | — | ARAG、AgentDR |
| L2 · 检索流程 | 粗到细、迭代反思、多来源融合 | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[iAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent)、[AgentCF++](https://arxiv.org/abs/2502.13843) · [代码](https://github.com/jhliu0807/AgentCF-plus)、[AgentCF](https://arxiv.org/abs/2310.09233) · [代码](https://github.com/leoleojie/AgentCF-WWW) | — | ARAG |
| L3 · 推荐工具 | 召回、排序及推荐流程组件 | [TAIRA](https://arxiv.org/abs/2506.23485) · [代码](https://github.com/USTC-StarTeam/TAIRA)、[RecAI](https://arxiv.org/abs/2403.06465) · [代码](https://github.com/microsoft/RecAI) | [ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) · [代码](https://github.com/Go0day/ToolRec-Code) | IRF、Agent0、AgentDR、LLMRecAgent、AdaptJobRec、CDA4Rec、RouteLLM、CoRAL |
| L3 · 外部信息工具 | 外部检索和事实来源 | [RecAI](https://arxiv.org/abs/2403.06465) · [代码](https://github.com/microsoft/RecAI) | [iAgent](https://aclanthology.org/2025.findings-acl.928/) · [代码](https://github.com/agiresearch/iAgent) | AgenticRAG、GRS |
| L3 · 属性工具 | 商品属性和请求约束 | — | [ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) · [代码](https://github.com/Go0day/ToolRec-Code) | OptiRAG-Rec、MAP、SmartEats、CSHI |
| L3 · 多模态工具 | 视觉、文本等异质证据 | — | [HuggingGPT](https://arxiv.org/abs/2303.17580) · [代码](https://github.com/microsoft/JARVIS) | RAG-VisualRec、C-LINK Agent、VRAgent-R1 |
| L4 · 交互规划 | 根据反馈或预期更新计划 | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[ECPO](https://aclanthology.org/2025.findings-acl.307/) · [代码](https://github.com/XueyangFeng/ECPO) | — | — |
| L4 · 表示规划 | 丰富用户和商品表示、迁移兴趣 | [AgentCF](https://arxiv.org/abs/2310.09233) · [代码](https://github.com/leoleojie/AgentCF-WWW)、[AgentCF++](https://arxiv.org/abs/2502.13843) · [代码](https://github.com/jhliu0807/AgentCF-plus) | [HARP](https://arxiv.org/abs/2611.05319) · [代码](https://github.com/Jove-Zhen/HARP) | — |
| L4 · 排序规划 | 推理重排和规划后的候选筛选 | [TAIRA](https://arxiv.org/abs/2506.23485) · [代码](https://github.com/USTC-StarTeam/TAIRA) | [MoRE](https://doi.org/10.1145/3705328.3748055) · [代码](https://github.com/E-qin/MoRE-Rec)、[Re2LLM](https://arxiv.org/abs/2403.16427) · [代码](https://github.com/wang1351/Re2LLM) | AKF-Agent、BiLLP |

## §4 · Agent 主导推荐

| 图中分支 | 研究内容 | 图中项目及公开资源 | 补充对照 | 图中其他工作 |
|---|---|---|---|---|
| L4 · 画像 | 长期偏好与当前任务偏好 | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent) | [HARP](https://arxiv.org/abs/2611.05319) · [代码](https://github.com/Jove-Zhen/HARP) | Instruct2Rec |
| L4 · 记忆 | 工作、情节和语义记忆 | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) · [代码](https://github.com/Go0day/ToolRec-Code)、[AgentRecBench](https://arxiv.org/abs/2505.19623) · [基准数据](https://huggingface.co/datasets/SGJQovo/AgentRecBench)、[PUMA](https://arxiv.org/abs/2410.17236) · [代码](https://github.com/HongruCai/PersonalWAB)、[AFL](https://arxiv.org/abs/2410.20027) · [代码](https://github.com/Lanyu0303/AFL)、[RecAI](https://arxiv.org/abs/2403.06465) · [代码](https://github.com/microsoft/RecAI)、[MemRec](https://aclanthology.org/2026.acl-long.2061/) · [代码](https://github.com/rutgerswiselab/memrec) | [LION](https://arxiv.org/abs/2609.15598) · [代码](https://github.com/JazyJiang/Self-Evolving-Memory-for-Generative-Recommendation) | InstructAgent、AgentDR、RuleAgent、VibeMus、RecMind |
| L4 · 工具调用 | 推荐、外部信息、属性与多模态 | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[MACRec](https://arxiv.org/abs/2402.15235) · [代码](https://github.com/wzf2000/MACRec)、[ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) · [代码](https://github.com/Go0day/ToolRec-Code) | [HuggingGPT](https://arxiv.org/abs/2303.17580) · [代码](https://github.com/microsoft/JARVIS)、[RecToolBench](https://arxiv.org/abs/2609.30717) · [代码](https://github.com/ShawnChenn/RecToolBench) | RecMind、AgentDR、AgenticRAG、BiLLP、MAP、SmartEats、VRAgent-R1 |
| L4 · 工作流 | 推理与行动、先规划后执行、反思 | [MoRE](https://doi.org/10.1145/3705328.3748055) · [代码](https://github.com/E-qin/MoRE-Rec)、[Re2LLM](https://arxiv.org/abs/2403.16427) · [代码](https://github.com/wang1351/Re2LLM)、[InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent) | [SimRec](https://arxiv.org/abs/2611.15426) · [代码](https://github.com/ZJU-REAL/SimRec) | DRDT、R4ec、SRLF、RecMind、Instruct2Agent、BiLLP、T-PRA、AgentDR |
| L4 · 优化 | 自我反思与从反馈反思 | [ECPO](https://aclanthology.org/2025.findings-acl.307/) · [代码](https://github.com/XueyangFeng/ECPO) | [MoRE](https://doi.org/10.1145/3705328.3748055) · [代码](https://github.com/E-qin/MoRE-Rec) | T-PRA |
| L5 · 角色与协调 | 管理者与执行者、辩论、角色分工、协商 | [MACRec](https://arxiv.org/abs/2402.15235) · [代码](https://github.com/wzf2000/MACRec) | [Agent-R](https://arxiv.org/abs/2612.01134) · [代码](https://github.com/llm-ml/Agent-R)、[Decision4Rec](https://arxiv.org/abs/2610.26035) · [代码](https://github.com/marcopoli/decision4rec) | MultiCF、LLMOrch、MACRS、MATCHA、Collab-REC |
| L5 · 通信 | 自由消息、流程内通信、协商汇总 | [MACRec](https://arxiv.org/abs/2402.15235) · [代码](https://github.com/wzf2000/MACRec)、[TAIRA](https://arxiv.org/abs/2506.23485) · [代码](https://github.com/USTC-StarTeam/TAIRA) | [Agent-R](https://arxiv.org/abs/2612.01134) · [代码](https://github.com/llm-ml/Agent-R) | MAS4POI、ARAG、RecBot、MATCHA、MACRS、Collab-REC |
| L5 · 优化 | 改进协调、利用奖励或复用经验 | [TAIRA](https://arxiv.org/abs/2506.23485) · [代码](https://github.com/USTC-StarTeam/TAIRA) | [AFL](https://arxiv.org/abs/2410.20027) · [代码](https://github.com/Lanyu0303/AFL) | MACRS、ARAG、Collab-REC、RecBot |

## §5 · Agent 模拟

| 图中分支 | 研究内容 | 图中项目及公开资源 | 补充对照 | 图中其他工作 |
|---|---|---|---|---|
| 数据合成 | 生成可用于训练或评价的互动数据 | [TalkPlayData 2](https://arxiv.org/abs/2509.09685) · [数据](https://huggingface.co/datasets/talkpl-ai/TalkPlayData-2) | [SimRec](https://arxiv.org/abs/2611.15426) · [代码](https://github.com/ZJU-REAL/SimRec) | ColdLLM、LAUS、LLM-USim |
| 用户模拟 | 画像、记忆、可控性与行为校准 | [RecAgent](https://arxiv.org/abs/2306.02552) · [代码](https://github.com/RUC-GSAI/YuLan-Rec)、[Agent4Rec](https://arxiv.org/abs/2310.10108) · [代码](https://github.com/LehengTHU/Agent4Rec) | [AgentRecBench](https://arxiv.org/abs/2505.19623) · [基准数据](https://huggingface.co/datasets/SGJQovo/AgentRecBench)、[SimRec](https://arxiv.org/abs/2611.15426) · [代码](https://github.com/ZJU-REAL/SimRec) | Lusifer、CSHI、LAUS、ColdLLM |
| 多 Agent 环境 | 模拟用户、商家或创作者的闭环互动 | [CreAgent](https://arxiv.org/abs/2502.07307) · [代码](https://github.com/shawnye2000/CreAgent)、[RecInter](https://aclanthology.org/2025.emnlp-main.956/) · [代码](https://github.com/jinsong8/RecInter)、[AFL](https://arxiv.org/abs/2410.20027) · [代码](https://github.com/Lanyu0303/AFL) | — | RecoWorld、SimTok++、GGBond |

## §6 · 评价与基准

| 图中分支 | 研究内容 | 图中项目及公开资源 | 补充对照 | 图中其他工作 |
|---|---|---|---|---|
| 推荐 Agent · 推荐效果 | 排序质量与对话成功 | [InteRecAgent](https://doi.org/10.1145/3731446) · [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent)、[ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) · [代码](https://github.com/Go0day/ToolRec-Code)、[ECPO](https://aclanthology.org/2025.findings-acl.307/) · [代码](https://github.com/XueyangFeng/ECPO) | [τ-Rec](https://arxiv.org/abs/2606.10156) · [代码](https://github.com/nbharaths/tau-rec)、[τ-Rec-Books](https://arxiv.org/abs/2611.04459) · [基准目录](https://github.com/nbharaths/tau-rec/tree/main/data/tracks/books-wikidata-v2) | AgentDR、ColdLLM、MACRS、RecBot、SmartEats |
| 推荐 Agent · 输出质量 | 解释质量与检索证据忠实度 | — | [RecToolBench](https://arxiv.org/abs/2609.30717) · [代码](https://github.com/ShawnChenn/RecToolBench)、[τ-Rec](https://arxiv.org/abs/2606.10156) · [代码](https://github.com/nbharaths/tau-rec) | MADREC、REXHA、CARTS、C-LINK、RA-Rec、CORAL、ARAG、AgenticRAG |
| 推荐 Agent · 行动质量 | 考察工具、规划、记忆、稳健性和隐私 | [ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) · [代码](https://github.com/Go0day/ToolRec-Code)、[TAIRA](https://arxiv.org/abs/2506.23485) · [代码](https://github.com/USTC-StarTeam/TAIRA)、[MACRec](https://arxiv.org/abs/2402.15235) · [代码](https://github.com/wzf2000/MACRec) | [RecToolBench](https://arxiv.org/abs/2609.30717) · [代码](https://github.com/ShawnChenn/RecToolBench)、[τ-Rec-Books](https://arxiv.org/abs/2611.04459) · [基准目录](https://github.com/nbharaths/tau-rec/tree/main/data/tracks/books-wikidata-v2) | RecMind、MATCHA、Collab-REC；投毒与隐私研究见原图 |
| 模拟 Agent · 模拟有效性 | 分布保真、行为真实性和校准 | [RecAgent](https://arxiv.org/abs/2306.02552) · [代码](https://github.com/RUC-GSAI/YuLan-Rec)、[Agent4Rec](https://arxiv.org/abs/2310.10108) · [代码](https://github.com/LehengTHU/Agent4Rec) | [AgentRecBench](https://arxiv.org/abs/2505.19623) · [基准数据](https://huggingface.co/datasets/SGJQovo/AgentRecBench) | AlignUSER、CSHI、RecUserSim、LAUS-News |
| 模拟 Agent · 下游效用 | 模拟交互能否改善后续推荐训练或评测 | — | [AFL](https://arxiv.org/abs/2410.20027) · [代码](https://github.com/Lanyu0303/AFL)、[SimRec](https://arxiv.org/abs/2611.15426) · [代码](https://github.com/ZJU-REAL/SimRec) | LLM-USim、RecoWorld、ColdLLM |

## 相邻方向

以下项目服务于研发或开放式方案搜索，可用于对照，但原图的推荐和评价分支未涵盖这些任务。

- 推荐算法研发基准 [AutoRSE](https://arxiv.org/abs/2610.37228) · [代码](https://github.com/Ray-Tiann/AutoRSE)
- 开放式方案搜索 [QD-Rec](https://arxiv.org/abs/2610.23470) · [代码](https://github.com/SakanaAI/QD-Rec)
