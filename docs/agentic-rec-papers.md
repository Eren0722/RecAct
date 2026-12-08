# Agentic Rec 论文索引

更新于 2026 年 12 月 8 日。面向组会和课题入门，收录公开论文、作者仓库和评测资源。标为 arXiv 的条目按预印本阅读，日期为首发月份。

- [先读综述](#先读综述)
- [近期论文](#近期论文)
- [论文代码索引](#论文代码索引)
- [按角色读论文](#按角色读论文)
- [按能力找论文](#按能力找论文)
- [评价与基准](#评价与基准)

## 先读综述

**Lin et al., [Autonomous Information Seeking: A Roadmap for Agentic Recommender Systems](https://arxiv.org/abs/2607.04433)**（2026-07，arXiv）。建议先读 [§2.3 双轴分类](https://arxiv.org/html/2607.04433#S2.SS3) 和图 4，再按课题阅读 §3–5，最后用 [§6 评价](https://arxiv.org/html/2607.04433#S6) 检查实验。

| 综述的两个轴 | 怎么用 |
|---|---|
| **宏观角色** | §3 的 Agentic Augmentation 由 Agent 协助已有推荐流程。§4 的 Agentic Replacement 由 Agent 主导推荐。§5 的 Agentic Simulation 让 Agent 模拟用户、反馈或环境。 |
| **自治程度（LoA）** | 综述重点讨论 L2 检索增强、L3 工具编排、L4 单 Agent 规划、L5 多 Agent 协作。判断时看系统允许 Agent 做出哪些决策，以及后续动作是否会随观测变化。 |

Memory 和 Tool-Using 是综述作者在 [§4.2 单 Agent 推荐器](https://arxiv.org/html/2607.04433#S4.SS2) 中明确列出的两类**组件**，对应 §4.2.2 和 §4.2.3。同层还有 Profile、Workflow 和 Optimization。工具驱动辅助也在 [§3.2](https://arxiv.org/html/2607.04433#S3.SS2) 单列一节。下文将这些组件作为跨角色阅读标签。论文的角色仍按 §2.3 的宏观角色判断。

## 近期论文

| 首发 | 工作 | 组会先看哪一处 |
|---|---|---|
| 2026-12 | [Agent-R](https://arxiv.org/abs/2612.01134) | 规划 Agent 如何在固定预算内选择召回路径，排序 Agent 如何使用用户记忆和多路推荐信号。 |
| 2026-11 | [Experience-Driven Online Learning for Agentic Recommender Systems（OEAR）](https://arxiv.org/abs/2611.36008) | 运行轨迹如何提炼成可迁移经验，以及作者如何将经验蒸馏给推荐 Agent 和用户模拟器。 |
| 2026-11 | [Agentic Waterfall](https://arxiv.org/abs/2611.34407) | 浏览行为和显式意图如何更新持久状态，再改变下一轮检索与排序。 |
| 2026-11 | [SimRec](https://arxiv.org/abs/2611.15426) | 用户模拟器如何基于当前任务给反馈，推荐 Agent 何时搜索、追问或推荐。 |
| 2026-11 | [Memory-Aware Multi-Agent Architecture for Conversational Recommendation](https://arxiv.org/abs/2611.08718) | 跨会话记忆如何进入查询与对话编排，实验如何检验跨会话信息利用。 |
| 2026-11 | [τ-Rec-Books](https://arxiv.org/abs/2611.04459) | 规则模拟用户如何逐步披露需求，基准如何用目录元数据自动判分。 |
| 2026-10 | [AGR](https://arxiv.org/abs/2610.26831) | 生成式检索怎样按需调用特征工具，以及工具取得的异质特征在何处进入检索。 |
| 2026-09 | [LION](https://arxiv.org/abs/2609.15598) | 生成式推荐如何用稀疏键值记忆隔离不同的偏好变化，适合与文本型记忆对读。 |

## 论文代码索引

把综述引用的项目和近期公开发布的项目放在一起。能力标签用于查找起点，一个项目可以有多个标签。下表链接到公开的作者实现或基准入口。各项目的许可和运行条件以其仓库说明为准。

| 方向 | 论文 | 作者代码或基准 | 代码里先看什么 |
|---|---|---|---|
| 记忆 · 协同 | [AgentCF](https://arxiv.org/abs/2310.09233) | [AgentCF](https://github.com/leoleojie/AgentCF-WWW) | 用户与物品 Agent 的记忆读写 |
| 记忆 · 跨域 | [AgentCF++](https://arxiv.org/abs/2502.13843) | [AgentCF-plus](https://github.com/jhliu0807/AgentCF-plus) | 双层记忆与兴趣组共享记忆 |
| 记忆 · 用户画像 | [PUMA](https://arxiv.org/abs/2410.17236) | [PersonalWAB](https://github.com/HongruCai/PersonalWAB) | 个性化 Web Agent 的情节记忆，属于相邻任务 |
| 记忆 · 协同 | [MemRec](https://aclanthology.org/2026.acl-long.2061/) | [MemRec](https://github.com/rutgerswiselab/memrec) | 协同记忆的构建和检索 |
| 记忆 · 持续适应 | [LION](https://arxiv.org/abs/2609.15598) | [Self-Evolving-Memory](https://github.com/JazyJiang/Self-Evolving-Memory-for-Generative-Recommendation) | 稀疏键值记忆和持续更新 |
| 工具 · 外部信息 | [iAgent](https://aclanthology.org/2025.findings-acl.928/) | [iAgent](https://github.com/agiresearch/iAgent) | 用户指令与平台推荐之间的接口 |
| 工具 · 属性 | [ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) | [ToolRec-Code](https://github.com/Go0day/ToolRec-Code) | 属性推荐与检索工具 |
| 工具 · 工作流 | [InteRecAgent](https://doi.org/10.1145/3731446) | [RecAI / InteRecAgent](https://github.com/microsoft/RecAI/tree/main/InteRecAgent) | 候选缓冲区和工具调用 |
| 规划 · 用户预期 | [ECPO](https://aclanthology.org/2025.findings-acl.307/) | [ECPO](https://github.com/XueyangFeng/ECPO) | 用户期望确认、逐轮反馈和偏好样本构造 |
| 规划 · 反思学习 | [Re2LLM](https://arxiv.org/abs/2403.16427) | [Re2LLM](https://github.com/wang1351/Re2LLM) | 如何从会话推荐错误中生成并选取反思提示 |
| 规划 · 反思学习 | [MoRE](https://doi.org/10.1145/3705328.3748055) | [MoRE-Rec](https://github.com/E-qin/MoRE-Rec) | 反思提示的生成、迭代与选择 |
| 多 Agent · 工作流 | [MACRec](https://arxiv.org/abs/2402.15235) | [MACRec](https://github.com/wzf2000/MACRec) | Manager 如何调度各角色 |
| 多 Agent · 检索与排序 | [Agent-R](https://arxiv.org/abs/2612.01134) | [Agent-R](https://github.com/llm-ml/Agent-R) | 规划、记忆、排序三个 Agent 与候选预算 |
| 模拟 · 反馈优化 | [AFL](https://arxiv.org/abs/2410.20027) | [AFL](https://github.com/Lanyu0303/AFL) | 推荐 Agent 和用户 Agent 的反馈循环 |
| 模拟 · 用户行为 | [Agent4Rec](https://arxiv.org/abs/2310.10108) | [Agent4Rec](https://github.com/LehengTHU/Agent4Rec) | 用户画像、记忆和动作模块 |
| 模拟 · 环境 | [RecInter](https://aclanthology.org/2025.emnlp-main.956/) | [RecInter](https://github.com/jinsong8/RecInter) | 用户和商家动作如何更新环境 |
| 模拟 · 工具与追问 | [SimRec](https://arxiv.org/abs/2611.15426) | [SimRec](https://github.com/ZJU-REAL/SimRec) | 工具运行时、模拟用户和留出评测 |
| 评测 · 对话 | [τ-Rec](https://arxiv.org/abs/2606.10156) | [tau-rec](https://github.com/nbharaths/tau-rec) | 电影任务环境和可验证评分 |
| 评测 · 需求澄清 | [τ-Rec-Books](https://arxiv.org/abs/2611.04459) | [Books track](https://github.com/nbharaths/tau-rec/tree/main/data/tracks/books-wikidata-v2) | 图书元数据、规则模拟用户和任务校验 |

[ARAG](https://arxiv.org/abs/2506.21931) 另有一份 [NVIDIA 参考实现](https://github.com/NVIDIA-AI-Blueprints/Retail-Agentic-Commerce/blob/main/docs/features/feature-07-recommendation-agent.md)，适合参考多 Agent 串接方式，实验配置需以各自材料为准。

## 按角色读论文

### 1. Agent 辅助推荐器

对应综述 §3 的检索增强、工具驱动与规划辅助。读论文时先画出 Agent 和候选生成器、评分器之间的调用关系。

| 工作 | 发表或首发 | 阅读重点 | 资源 |
|---|---|---|---|
| [ARAG](https://arxiv.org/abs/2506.21931) | 2025，arXiv | 检索增强入口。看用户上下文和候选证据怎样进入推荐流水线。 | [综述 §3.1](https://arxiv.org/html/2607.04433#S3.SS1) |
| [iAgent](https://aclanthology.org/2025.findings-acl.928/) | Findings ACL 2025 | 用户指令如何经由 Agent 传给推荐平台。适合对比指令遵循和单纯排序。 | 论文页 |
| [ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) | SIGIR 2024 | 属性工具如何提供协同相关性，规划器如何选取查询属性。 | [代码](https://github.com/Go0day/ToolRec-Code) |
| [AGR](https://arxiv.org/abs/2610.26831) | 2026-10，arXiv | 按需访问异质特征的生成式检索。适合与固定提供特征的方案比较。 | 论文页 |
| [RecMind](https://aclanthology.org/2024.findings-naacl.271/) | Findings NAACL 2024 | 规划时怎样利用历史推理路径、记忆和外部工具。综述在 §2.3 将其列为增强例子，也在 §4 讨论其组件。 | 论文页 |

### 2. Agent 主导推荐

对应综述 §4。单 Agent 可按画像、记忆、工具、工作流和优化读。多 Agent 再看分工、通信与冲突怎么解决。

| 工作 | 发表或首发 | 阅读重点 | 资源 |
|---|---|---|---|
| [InteRecAgent](https://doi.org/10.1145/3731446) | ACM TOIS 2025 | 将检索与排序器作为工具，由 Agent 解释意图和规划。适合读工具接口与候选缓冲区。 | [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent) |
| [MemRec](https://aclanthology.org/2026.acl-long.2061/) | ACL 2026 | 协同记忆如何提供单个用户历史以外的信息。读记忆构建、检索和相关消融。 | [代码](https://github.com/rutgerswiselab/memrec) |
| [ChainRec](https://arxiv.org/abs/2602.10490) | 2026-02，arXiv | 根据用户情境路由工具链。适合和固定工具顺序对读。 | 论文页 |
| [MACRec](https://arxiv.org/abs/2402.15235) | SIGIR 2024 | 多角色分工与协调。先跟踪同一请求在各角色间传递了哪些信息。 | [代码](https://github.com/wzf2000/MACRec) |
| [Shape Your Feed](https://arxiv.org/abs/2608.06632) | 2026-08，arXiv | 对话指令如何改变个性化 feed，适合读工业场景的接口和评价。 | 论文页 |
| [Agent-R](https://arxiv.org/abs/2612.01134) | 2026-12，arXiv | 规划与排序由两个 Agent 分担，结合多路推荐器。对照召回路径调度与排序阶段的作用。 | 论文页 |
| [Agentic Waterfall](https://arxiv.org/abs/2611.34407) | 2026-11，arXiv | 持久状态、交互式修改与推荐控制器的闭环。 | 论文页 |
| [Memory-Aware Multi-Agent Architecture](https://arxiv.org/abs/2611.08718) | 2026-11，arXiv | 跨会话记忆、查询构造和多角色编排。 | 论文页 |
| [OEAR](https://arxiv.org/abs/2611.36008) | 2026-11，arXiv | 经验蒸馏与在线迭代，推荐和模拟两侧都值得读。 | 论文页 |

### 3. Agent 模拟用户与环境

对应综述 §5 的数据合成、用户模拟与闭环环境。SimRec 同时包含推荐 Agent 和模拟器，这里从模拟反馈的用途切入。

| 工作 | 发表或首发 | 阅读重点 | 资源 |
|---|---|---|---|
| [Agent4Rec](https://arxiv.org/abs/2310.10108) | SIGIR 2024 | 画像、记忆和动作如何合成用户行为，模拟偏好怎样验证。 | [代码](https://github.com/LehengTHU/Agent4Rec) |
| [RecoWorld](https://doi.org/10.1145/3774905.3794661) | The Web Conference 2026 Companion | 用户与推荐 Agent 在 feed 中形成的闭环，以及反馈如何影响后续交互。 | 论文页 |
| [RecInter](https://arxiv.org/abs/2505.16429) | 2025，arXiv | 用户和商家 Agent 的行为可以改变环境状态，适合与静态模拟器对照。 | 论文页 |
| [SimRec](https://arxiv.org/abs/2611.15426) | 2026-11，arXiv | 用任务条件化的模拟反馈提供训练轨迹。读模拟用户能看见什么、反馈如何生成。 | 论文页 |

## 按能力找论文

| 想找什么 | 先读什么 | 读完要能回答的问题 |
|---|---|---|
| **Profile／用户画像与约束** | iAgent、Shape Your Feed、τ-Rec-Books | 长期偏好与当前请求各来自哪里？哪些约束需要追问才能确认？ |
| **Memory／工作记忆、情节记忆、语义记忆** | MemRec、Memory-Aware Multi-Agent Architecture、Agent4Rec | 存什么、何时更新、根据什么检索？拿掉或打乱记忆后，改变的是内容、动作还是最终结果？ |
| **Tool／工具调用** | ToolRec、InteRecAgent、AGR | 工具返回了什么额外信息？信息在哪一步消费？失败、空回执与耗时怎么算？ |
| **Workflow／规划与工具编排** | RecMind、ChainRec、Agent-R、SimRec | 谁决定下一步？第一次回执能否改变下一次动作？固定顺序在同预算下表现如何？ |
| **Optimization／反馈与迭代** | OEAR、SimRec | 反馈来自真实交互还是模拟？优化目标是否能解释最终任务的变化？ |
| **Communication／多 Agent 协作** | MACRec、Agent-R、RecInter | 角色看到什么、交换什么？多角色的增量如何与增加同等调用开销区分？ |

## 评价与基准

这一组是综述 §6 的横向读法。优先记录推荐质量、需求满足、行动质量和成本。模拟评价时，单列模拟器的校准证据。

| 工作 | 评价对象 | 建议对照 |
|---|---|---|
| [AgentRecBench](https://arxiv.org/abs/2505.19623)（2025，arXiv） | 在经典推荐、兴趣变化和冷启动等场景比较 Agentic 推荐器。 | 同一交互协议下比较推荐质量与对话、工具开销。 |
| [τ-Rec](https://arxiv.org/abs/2606.10156)（2026-06，arXiv） | 对话推荐的可验证任务和约束。 | 将任务成功与交互轮数、可核验条件满足分开报告。 |
| [τ-Rec-Books](https://arxiv.org/abs/2611.04459)（2026-11，arXiv） | 有披露控制的书籍需求询问。 | 比较直接推荐和主动追问，并核对模型问到的约束。 |

**第一次组会**可以从综述 §2.3、MemRec、ToolRec、Agent-R 和 τ-Rec-Books 各选一篇或一节。每组用一页报告交代角色、工具或记忆的输入输出、决定如何改变、采用的对照和评测成本。

**维护方式**沿用 [LLM-Agent-Paper-List](https://github.com/WooooDyy/LLM-Agent-Paper-List) 这类项目的主题目录、论文与资源分列、PR 补充条目的做法。新增条目提供原文链接、日期或正式 venue、主要角色、能力标签和一句阅读提示。作者仓库、数据和代码仅在有公开出处时附上。
