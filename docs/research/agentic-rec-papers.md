# Agentic Rec 论文索引

[文档首页](../README.md) · [长期论文库](../../papers/library.md) · [每周论文简报](../../papers/README.md)

更新于 2026 年 12 月 28 日。面向组会和课题入门，收录公开论文、作者仓库和评测资源。首发取最早核实的公开日期，正式版本单独标注。

- [先读综述](#先读综述)
- [综述之后的论文](#综述之后的论文)
- [按综述第 7 页找代码](survey-page7-projects.md)
- [Agentic Rec / GR 专题](agentic-gr-reading.md)
- [推荐系统自改进（RSI）专题](recommender-rsi.md)
- [综述原表分类](survey-taxonomy.md)
- [综述全部参考文献](survey-bibliography.md)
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

## 综述之后的论文

以综述 v1 首次公开日 **2026-07-05** 为界，完整周检索截至 **2026-12-27 UTC**。对照 arXiv、OpenReview、会议日程、ACL Anthology、出版方和论文参考文献。表中按首发日期选列代表作，完整条目见[长期论文库](../../papers/library.md)。

作者代码列中的“未核实”表示本轮没有确认到对应的公开作者实现。专题中的 [Agentic GR](agentic-gr-reading.md#agentic-gr) 按推理时的工具调用或推荐路径决策单独筛选。

12 月 21–27 日自动检出的 MemVista 和 AdaptTour 都已提前公开。前一周的 MosaicRec 也有更早的 OpenReview 记录。三篇均按下表首发日归档。

| 首发 | 工作 | 方向 | 读什么 | 作者代码或基准 |
|---|---|---|---|---|
| 2026-12-18 | [Tare](https://arxiv.org/abs/2612.31572) · [AutoR² 录用名单](https://autor2-workshop.github.io/WSDM2027/papers.html) | RSI · 评测 | 从实验记录中还原每种方法的调参次数，估计给基线同等搜索预算后还能保留多少收益。 | 未核实 |
| 2026-12-18 | [Regional Sandbox](https://arxiv.org/abs/2612.30146) | RSI · 工业评估 | 保留一个地区的完整交互图。Agent 读取实验记录，决定停止哪些试验、哪些改动值得送入全量评估。 | 未核实 |
| 2026-12-15 | [EvoDRL](https://arxiv.org/abs/2612.24603) | RSI · 决策策略 | 只看推荐实验。用稀疏反馈迭代策略，再把多个策略的判断蒸馏给小模型。 | 未核实 |
| 2026-12-14 | [RxMAS](https://arxiv.org/abs/2612.22478) | 多 Agent · 证据检索 | 分开处理续用和新增用药候选，再结合处方记录与医学知识审查整组建议。 | 未核实 |
| 2026-12-14 | [HabitSim](https://arxiv.org/abs/2612.21573) | 模拟 · 跨会话习惯 | 在短视频推荐中模拟观看和离开行为，检验模拟用户与真实日志对不同策略的评价是否一致。 | 未核实 |
| 2026-12-11 | [CHARMED](https://arxiv.org/abs/2612.17860) | 工具 · 证据检索 | 分开看规划器找回了哪些用药候选、压缩时丢掉了什么，以及选择器最终采用了哪些证据。 | [论文所附匿名代码](https://anonymous.4open.science/r/CHARMED-532A/) |
| 2026-12-10 | [BluePen](https://arxiv.org/abs/2612.17625) · [项目](https://brihijoshi.github.io/bluepen/) | 交互 · 偏好澄清 | 只看图书推荐任务。访谈模型学习哪些偏好值得追问，以及何时停止提问。 | [作者代码](https://github.com/brihijoshi/bluepen) |
| 2026-12-10 | [R³Coach](https://arxiv.org/abs/2612.17565) | 多模态 · 动作推荐 | 推荐 Agent 结合练习意图和当前姿态检索可预览动作。动作纠正由另一角色负责。 | 仓库仅预告 |
| 2026-12-08 | [Consilient persona induction](https://arxiv.org/abs/2612.29581) · [WMHS 邀请报告摘要](https://github.com/wmhs-neurips/WMHS/commit/7a3c1e811577eab046915b146e2e3d51e7322184) | 模拟 · 选择预测 | 用不同情境下的行为归纳偏好，在实际曝光的片单中预测选择。12 月 17 日的预印本与报告摘要合并计一次。 | 未核实 |
| 2026-12-08 | [PAIR](https://arxiv.org/abs/2612.38177) | 工作流 · 研究方向推荐 | 从论文生成候选研究方向。只把脱敏问题交给外部模型，在本地两两比较候选并选出推荐。 | 未核实 |
| 2026-12-08 | [EvoUSR](https://arxiv.org/abs/2612.13269) | 模拟 · 用户决策 | 用少量真实选择修订教师的判断规则，再让教师为小型用户模拟器生成训练信号。 | [作者代码](https://github.com/chenghaoYang/evousr) |
| 2026-12-07 | [Callboard](https://arxiv.org/abs/2612.11364) | 工具 · 投稿场所推荐 | 查询相似论文的发表去向，依据检索结果推荐期刊或会议。只看推荐环节。 | [作者代码](https://github.com/fabian-lu/callboard) |
| 2026-12-07 | [AgentCR](https://arxiv.org/abs/2612.11277) | 记忆 · 多 Agent 优化 | 同一段推荐经历可以提炼为可复用的偏好，也可以用来训练排序策略。比较两条路径的作用。 | [作者代码](https://github.com/llm-ml/AgentCR) |
| 2026-12-05 | [Search, Sources and Facts](https://arxiv.org/abs/2612.09228) | 工具 · 外部检索 | 比较开放和关闭搜索工具时的汽车品牌推荐，追踪实际查询、引用来源与选择变化。 | [仅数据](https://doi.org/10.5281/zenodo.24817524) |
| 2026-12-05 | [NOVA-AutoResearch](https://arxiv.org/abs/2612.08441) | RSI · 推荐模型优化 | 限推荐实验。看多个研究 Agent 怎样共享实验记录，分别探索模型改动。 | 未核实 |
| 2026-12-03 | [MARPA](https://arxiv.org/abs/2612.04820) | 多 Agent · 个性化推荐 | 结合可穿戴设备的时序数据和生活约束，判断哪些时段适合推荐活动。 | 未核实 |
| 2026-12-03 | [DealAgent](https://doi.org/10.1038/s41598-026-82871-2) · Scientific Reports | Agent 主导 · 交易决策 | 把推荐转成带价格、配送和商品约束的动作规划，并保留人工确认环节。 | 未核实 |
| 2026-12-01 | [MedDR](https://arxiv.org/abs/2612.32030) · [作者公开摘要](https://github.com/lixiang-222/MedDR/blob/85afe4ecf9335a9e955fce75539a69c0be5d5428/README.md) | 工具 · 主动寻证 | 围绕候选用药的分歧逐步提问，检验每次取证对最终推荐的贡献。12 月 19 日上传预印本。 | [作者代码](https://github.com/lixiang-222/MedDR) |
| 2026-12-01 | [Agent-R](https://arxiv.org/abs/2612.01134) | 多 Agent · 检索与排序 | 固定候选预算下怎样协调多路召回，如何把记忆与候选信号交给排序 Agent。 | [入口](https://github.com/llm-ml/Agent-R) |
| 2026-11-29 | [CRAFTS](https://arxiv.org/abs/2611.39730) | Agent 主导 · 技能与反馈 | 根据当前请求调用可迁移的判断技能，用失败轨迹修订技能库。 | [作者代码](https://github.com/ooYooYoo/CRAFTS_code) |
| 2026-11-26 | [WeightRec](https://arxiv.org/abs/2611.36398) | Agent 辅助 · RSI | Agent 诊断推荐器、提出权重编辑，再用后续交互验证是否采用。 | 未核实 |
| 2026-11-26 | [OEAR](https://arxiv.org/abs/2611.36008) | 优化 · 在线学习 | 从运行轨迹提炼经验，再将经验蒸馏给推荐 Agent 和用户模拟器。 | 未核实 |
| 2026-11-25 | [Agentic Waterfall](https://arxiv.org/abs/2611.34407) | 需求与状态 | 浏览行为和显式意图写入持续状态，再驱动后续信息发现与排序。 | [作者代码](https://github.com/XiaoLuoLYG/Agentic-Waterfall) |
| 2026-11-23 | [PoSE-MARL](https://doi.org/10.1007/s44443-026-01537-1) · 期刊在线发表 | 多 Agent · 协调 | 采用多智能体强化学习，考察不同旅行诉求的协商如何改变个性化旅游推荐。 | 未核实 |
| 2026-11-22 | [Weight Coding](https://arxiv.org/abs/2611.29613) | RSI · 权重编辑 | Agent 提出局部权重修改，用缓存的前向评估决定哪些改动值得组合。 | 未核实 |
| 2026-11-19 | [ARES](https://neurips.cc/virtual/2026/poster/139784) · [公开记录](https://openreview.net/forum?id=4zC2OLTIPd) | 模拟 · 评测 | 换一个用户模拟器，两种推荐策略的优劣结论还成立吗？ | [作者代码](https://github.com/neurips2026-ares-authors/ARES-Bench) |
| 2026-11-19 | [个性化行程规划](https://arxiv.org/abs/2611.25531) | 工具 · 协同规划 | 日程检查和实时查询如何约束行程推荐，方案评分如何触发修订。 | [作者代码](https://github.com/nimashaklaa/TravelPlanner_Research) |
| 2026-11-18 | [CURE](https://arxiv.org/abs/2612.04785) · [NeurIPS](https://neurips.cc/virtual/2026/poster/151750) · [公开记录](https://openreview.net/forum?id=YNBa2nmHd0) | 模拟 · 数据合成 | 两域用户不重叠时，多 Agent 如何把源域行为转换为可供目标域推荐器学习的信号。 | [作者代码](https://github.com/cpark88/CURE) |
| 2026-11-18 | [RECTHRY](https://arxiv.org/abs/2612.16576) · [AutoMLR Workshop](https://openreview.net/forum?id=91mjHN3kDp) | RSI · 假设验证 | 分开记录推荐模型的瓶颈假设、修改方案和实验结果，追踪失败怎样改变下一轮研究。 | 未核实 |
| 2026-11-18 | [MLE Agents](https://arxiv.org/abs/2611.23910) · [AutoMLR Workshop](https://openreview.net/forum?id=b2UcmSJTPK) | RSI · 工业推荐 | Agent 提出并实现排序模型改动，再比较并行实验结果。 | 未核实 |
| 2026-11-17 | [GuardAgent](https://arxiv.org/abs/2611.22274) | 可靠性 · 防护 | 用可更新的检测规则评估推荐系统对操纵性宣传文本的鲁棒性。 | 未核实 |
| 2026-11-16 | [Straight to the Product](https://arxiv.org/abs/2611.20378) | 评测 · 推荐后行为 | 把助手推荐的商品和后续到店访问对应起来，检查只统计直接点击会漏掉的行为。 | 未核实 |
| 2026-11-11 | [SimRec](https://arxiv.org/abs/2611.15426) | 模拟 · 交互 | 比较模拟反馈如何帮助推荐 Agent 决定搜索、追问或直接推荐。 | [入口](https://github.com/ZJU-REAL/SimRec) |
| 2026-11-09 | [ForeseeAgent](https://doi.org/10.1002/pra2.70278) · [ASIS&T 海报摘要](https://www.conftool.org/asist2026/index.php?form_date=2026-11-09&form_session=850&mode=table&page=browseSessions) | 画像 · 学术推荐 | 按问题、理论、方法和数据的匹配程度重排文献，用全文解释推荐。12 月 24 日在线出版。 | 未核实 |
| 2026-11-05 | [Visa Agentic Commerce Benchmark](https://arxiv.org/abs/2612.03215) · [基准发布](https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.22936.html) | 评测 · 购物助手 | 看购物助手如何澄清需求和筛选商品。按基准公开日归档，12 月 2 日的预印本不重复计入。 | 未核实 |
| 2026-11-03 | [τ-Rec-Books](https://arxiv.org/abs/2611.04459) | 评测 · 需求澄清 | 以规则模拟用户控制需求披露，用图书目录元数据自动判分。 | [入口](https://github.com/nbharaths/tau-rec/tree/main/data/tracks/books-wikidata-v2) |
| 2026-11-03 | [Toward User-Centered Agentic Recommendation](https://arxiv.org/abs/2611.04203) | 理论 · 平台竞争 | 建模用户 Agent 消费后验证商品事实及平台竞争的影响。 | 未核实 |
| 2026-11-03 | [HARP](https://arxiv.org/abs/2611.05319) · [NeurIPS](https://neurips.cc/virtual/2026/poster/150693) | 画像 · 检索 | 在冻结模型下，用用户和商品双画像做检索，并检查单轮反思更新的作用。 | [作者代码](https://github.com/Jove-Zhen/HARP) |
| 2026-11-01 | [EvoRec](https://arxiv.org/abs/2611.01977) | 规划 · 反思 | 分析需求识别、预算分配和执行记录如何进入动态反思树。 | 未核实 |
| 2026-10-22 | [UserArena](https://arxiv.org/abs/2610.30932) | 评测 · 长程模拟 | 检查会话轨迹级评价及模拟结果与线上 A/B 的一致性。 | [作者代码](https://github.com/RecGPT-Team/UserArena) |
| 2026-10-21 | [FAIRGate](https://arxiv.org/abs/2610.30359) | 规划 · 公平 | 按当前候选与曝光约束，从预定义策略库选择重排策略。 | 未核实 |
| 2026-10-19 | [Decision4Rec](https://arxiv.org/abs/2610.26035) | 多 Agent · 决策 | 将知识图谱事实、候选 Agent 和概率型决策模型接到统一决策流程。 | [入口](https://github.com/marcopoli/decision4rec) |
| 2026-10-19 | [CATH](https://arxiv.org/abs/2610.25801) | 工具 · 缺失模态 | 根据可用的文本与图像证据，为下一地点推荐选择互补角色。 | 未核实 |
| 2026-10-19 | [AGR](https://arxiv.org/abs/2610.26831) | 工具 · 生成式检索 | 观察异质特征在什么时点被调用，以及怎样进入生成式检索。 | 未核实 |
| 2026-10-06 | [MediateRec / PAMO](https://arxiv.org/abs/2610.07588) | 记忆 · 跨平台 | 用授权的跨平台历史改写平台排序，配对统计找回与误覆盖。 | 未核实 |
| 2026-10-03 | [MemVista](https://arxiv.org/abs/2612.34311) · [OpenReview](https://openreview.net/forum?id=EXdcc8G3az) | 记忆 · 偏好提取 | 从推荐错误中学习不同领域应保留的历史信息。与 MemRec 和 AtomRec 对读，区分信息提取、存储和检索的作用。 | 未核实 |
| 2026-10-03 | [MosaicRec](https://arxiv.org/abs/2612.31020) · [OpenReview](https://openreview.net/forum?id=kWfyqJ8dkd) | 评测 · 集合约束 | 若推荐组合不合规，先检查需求是否被正确转成约束，再检查候选组合是否满足约束。可与 [RecoAtlas](https://arxiv.org/abs/2605.18805) 对读。 | [作者代码](https://github.com/zhiyiscs/MosaicRec) |
| 2026-10-02 | [Memory-Aware Multi-Agent Architecture](https://arxiv.org/abs/2611.08718) · [BRACIS 2026](https://doi.org/10.1007/978-3-032-39892-5_25) | 记忆 · 多会话 | 把跨会话记忆接到查询与对话编排，关注持久信息如何影响推荐。 | 未核实 |
| 2026-10-01 | [AgentWebRec](https://arxiv.org/abs/2610.01705) | 工具 · 多来源寻证 | 在查询预算下，融合分散于多个用户侧 Agent 的证据。 | 未核实 |
| 2026-09-30 | [RealWorldShop](https://arxiv.org/abs/2609.38974) · [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.740/) | 评测 · 购物对话 | 用商品目录和用户模拟评价多目标、会变化约束的购物过程。 | 未核实 |
| 2026-09-29 | [ReMem](https://arxiv.org/abs/2609.37311) | 记忆 · 多模态 | 用 OCR 从商品截图提取事实，再结合动态记忆处理长上下文。 | 未核实 |
| 2026-09-26 | [PsyBer-Agent](https://arxiv.org/abs/2610.13989) | 模拟 · 用户状态 | 将疲劳、情绪和偏好变化纳入长程模拟，并用真实日志进行校准。 | [论文所附匿名代码](https://anonymous.4open.science/r/CC66F/) |
| 2026-09-25 | [RecToolBench](https://arxiv.org/abs/2609.30717) | 评测 · 工具编排 | 在模糊请求下分别考察单次、并行、串行和混合工具调用。 | [入口](https://github.com/ShawnChenn/RecToolBench) |
| 2026-09-25 | [AgentRecommender](https://arxiv.org/abs/2609.31166) | 工具 · 用户侧 | 用用户侧 Agent 组合平台推荐结果，执行用户添加的约束。 | 未核实 |
| 2026-09-04 | [AtomRec](https://arxiv.org/abs/2609.04882) | 记忆 · 协同 | 把用户和商品记忆拆成可独立更新的单元，对比多跳证据与单个邻居摘要。 | 未核实 |
| 2026-08-08 | [AdaptTour](https://arxiv.org/abs/2612.34647) · [CIKM 2026](https://doi.org/10.1145/3799682.3840259) | 工具 · 行程调整 | 按[公开复现包](https://github.com/kwanhui/public-adaptiveTourAgent-CIKM2026/commit/6dd1257514ff5105ab054d77ce010eaf00646d41)登记。旅途中根据新情况调整推荐。11 月 6 日在线发表，12 月 21 日上传预印本。 | [作者代码](https://github.com/kwanhui/public-adaptiveTourAgent-CIKM2026) |
| 2026-08-03 | [STEPS](https://arxiv.org/abs/2608.01949) · [RecSys 2026](https://recsys.acm.org/recsys26/session-4/) | 规划 · 主动触发 | 分析何时重新规划推送、何时发出推送，以及过滤器怎样减少调用。 | 未核实 |
| 2026-07-22 | [PRTA](https://arxiv.org/abs/2607.19739) · [RecSys 2026](https://doi.org/10.1145/3773078.3831794) | 工具 · 排序 | 单独研究如何用记忆调整推荐工具权重。公开实现只对应工具学习部分，不能据此复现 AgentDR 的全部推理流程。 | [作者代码](https://github.com/mdyfrank/RecToolAgent) |
| 2026-07-22 | [Who Are We Recommending To?](https://arxiv.org/abs/2609.11945) | 观点 · 用户代理 | 按偏好可表达性和结果可验证性，区分哪些推荐决策适合委托给 Agent。 | 未核实 |

### 综述之后发表的正式版本

- **MUSER** 用用户 Agent 管理多模态记忆，由推荐 Agent 结合记忆生成推荐。 **TMemAgent** 为推荐评测模拟跨域用户行为，由策略选择检索、更新或忘记记忆。两篇均见 CIKM 2026 正式论文，作为近期会议阅读材料。 [MUSER 原文](https://doi.org/10.1145/3799682.3841142) · [TMemAgent 原文](https://doi.org/10.1145/3799682.3840738) · [大会日程](https://cikm2026.diag.uniroma1.it/cikm-program/program.html)
- **SAGER** 按用户更新推荐策略技能，可与 CRAFTS 的跨用户技能迁移对读。 [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.872/) · [CRAFTS 相关工作](https://arxiv.org/html/2611.39730v1#S2)
- **RecToolBench** 检查意图模糊时的工具编排。 [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.1132/) · [作者代码](https://github.com/ShawnChenn/RecToolBench)

- [ScienceDB AI](https://arxiv.org/abs/2601.01118) 的预印本首发于 2026-01-03，[KDD 2026 论文集](https://doi.org/10.1145/3770855.3818479) 于 8 月 8 日上线。它研究如何使用工具检索和推荐科研数据集。
- [RSO](https://arxiv.org/abs/2509.26093) 首发于 2025-09-30，[ACM TOIS](https://doi.org/10.1145/3874557) 于 2026-12-15 在线发表。它研究对话推荐中如何选择交互策略，只记版本更新。
- [Collab-REC](https://doi.org/10.1145/3837862) 首发于 2025-08-20，ACM TORS 于 2026-08-03 在线发表。[作者代码](https://github.com/ashmibanerjee/collab-rec)
- **AgenticRec** 的预印本首发于 2026-03，正式版本发表于综述之后。关注工具轨迹训练和细粒度偏好区分。 [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.234/) · [首版预印本](https://arxiv.org/abs/2603.21613)
- **AgenticTagger** 的预印本首发于 2026-02，正式版本发表于综述之后。关注商品标签词表如何由多 Agent 提议、标注和验证。 [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.2069/) · [首版预印本](https://arxiv.org/abs/2602.05945)
- **τ-Rec** 的预印本首发于 2026-06，正式版本发表于综述之后。其后续 Books track 的首次公开日期列在上表。 [RecSys 2026](https://doi.org/10.1145/3773078.3831847) · [代码](https://github.com/nbharaths/tau-rec)

## 论文代码索引

把综述引用的项目和近期公开发布的项目放在一起。能力标签用于查找起点，一个项目可以有多个标签。下表链接到公开的作者实现或基准入口。各项目的许可和运行条件以其仓库说明为准。也可在[综述分类表](survey-taxonomy.md)按原分类查找代码。

| 方向 | 论文 | 作者代码或基准 | 代码里先看什么 |
|---|---|---|---|
| 记忆 · 协同 | [AgentCF](https://arxiv.org/abs/2310.09233) | [AgentCF](https://github.com/leoleojie/AgentCF-WWW) | 用户与物品 Agent 的记忆读写 |
| 记忆 · 跨域 | [AgentCF++](https://arxiv.org/abs/2502.13843) | [AgentCF-plus](https://github.com/jhliu0807/AgentCF-plus) | 双层记忆与兴趣组共享记忆 |
| 记忆 · 用户画像 | [PUMA](https://arxiv.org/abs/2410.17236) | [PersonalWAB](https://github.com/HongruCai/PersonalWAB) | 个性化 Web Agent 的情节记忆，属于相邻任务 |
| 记忆 · 协同 | [MemRec](https://aclanthology.org/2026.acl-long.2061/) | [MemRec](https://github.com/rutgerswiselab/memrec) | 协同记忆的构建和检索 |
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
| 画像 · 检索 | [HARP](https://arxiv.org/abs/2611.05319) | [入口](https://github.com/Jove-Zhen/HARP) | 在冻结模型下，用用户和商品双画像做检索，并检查单轮反思更新的作用。 |
| 评测 · 工具编排 | [RecToolBench](https://arxiv.org/abs/2609.30717) | [入口](https://github.com/ShawnChenn/RecToolBench) | 在模糊请求下分别考察单次、并行、串行和混合工具调用。 |
| 工具 · 多模态 | [HuggingGPT](https://arxiv.org/abs/2303.17580) | [JARVIS](https://github.com/microsoft/JARVIS) | 综述表 3 的通用工具示例。看怎样在模型之间分配任务。 |
| 工具 · 工作流 | [RecAI](https://arxiv.org/abs/2403.06465) | [RecAI](https://github.com/microsoft/RecAI) | 对照同一项目下的推荐 Agent 和评价模块。 |
| 评测 · 用户模拟 | [AgentRecBench](https://arxiv.org/abs/2505.19623) | [基准数据](https://huggingface.co/datasets/SGJQovo/AgentRecBench) | 普通、兴趣演化和冷启动三类场景。 |
| 多 Agent · 决策 | [Decision4Rec](https://arxiv.org/abs/2610.26035) | [入口](https://github.com/marcopoli/decision4rec) | 将知识图谱事实、候选 Agent 和概率型决策模型接到统一决策流程。 |
| 检索 · 商品事实 | [ItemRAG](https://arxiv.org/abs/2511.15141) | [ItemRAG](https://github.com/kswoo97/ItemRAG) | 从相邻商品补充候选和历史商品的描述。 |
| 规划 · 交互推荐 | [TAIRA](https://arxiv.org/abs/2506.23485) | [TAIRA](https://github.com/USTC-StarTeam/TAIRA) | 历史策略的提炼与规划 Agent 的调用轨迹。 |
| 模拟 · 数据合成 | [TalkPlayData 2](https://arxiv.org/abs/2509.09685) | [公开数据](https://huggingface.co/datasets/talkpl-ai/TalkPlayData-2) | 多模态音乐对话数据。 |
| 模拟 · 用户行为 | [RecAgent](https://arxiv.org/abs/2306.02552) | [YuLan-Rec](https://github.com/RUC-GSAI/YuLan-Rec) | 早期 RecAgent 实现的用户状态和社交环境。 |
| 模拟 · 创作者环境 | [CreAgent](https://arxiv.org/abs/2502.07307) | [CreAgent](https://github.com/shawnye2000/CreAgent) | 创作者、平台和用户之间的长期反馈。 |
| 工具 · 排序轨迹 | [AgenticRec](https://aclanthology.org/2026.findings-emnlp.234/) | [作者匿名实现](https://anonymous.4open.science/r/AgenticRec-FB16) | 工具轨迹训练与偏好区分。 |

[ARAG](https://arxiv.org/abs/2506.21931) 另有一份 [NVIDIA 参考实现](https://github.com/NVIDIA-AI-Blueprints/Retail-Agentic-Commerce/blob/main/docs/features/feature-07-recommendation-agent.md)，适合参考多 Agent 串接方式，实验配置需以各自材料为准。

## 按角色读论文

### 1. Agent 辅助推荐器

对应综述 §3 的检索增强、工具驱动与规划辅助。读论文时先画出 Agent 和候选生成器、评分器之间的调用关系。推理时按需读取异质特征的 AGR 见 [Agentic GR 专题](agentic-gr-reading.md#agentic-gr)。

| 工作 | 发表或首发 | 阅读重点 | 资源 |
|---|---|---|---|
| [ARAG](https://arxiv.org/abs/2506.21931) | 2025，arXiv | 检索增强入口。看用户上下文和候选证据怎样进入推荐流水线。 | [综述 §3.1](https://arxiv.org/html/2607.04433#S3.SS1) |
| [iAgent](https://aclanthology.org/2025.findings-acl.928/) | Findings ACL 2025 | 用户指令如何经由 Agent 传给推荐平台。适合对比指令遵循和单纯排序。 | 论文页 |
| [ToolRec](https://wujcan.github.io/papers/sigir24-toolrec.pdf) | SIGIR 2024 | 属性工具如何提供协同相关性，规划器如何选取查询属性。 | [代码](https://github.com/Go0day/ToolRec-Code) |
| [RecMind](https://aclanthology.org/2024.findings-naacl.271/) | Findings NAACL 2024 | 规划时怎样利用历史推理路径、记忆和外部工具。综述在 §2.3 将其列为增强例子，也在 §4 讨论其组件。 | 论文页 |

### 2. Agent 主导推荐

对应综述 §4。单 Agent 可按画像、记忆、工具、工作流和优化阅读，多 Agent 再看角色分工与冲突解决。Agent-R、Agentic Waterfall、跨会话记忆架构和 OEAR 见[近期论文表](#综述之后的论文)。

| 工作 | 发表或首发 | 阅读重点 | 资源 |
|---|---|---|---|
| [InteRecAgent](https://doi.org/10.1145/3731446) | ACM TOIS 2025 | 将检索与排序器作为工具，由 Agent 解释意图和规划。适合读工具接口与候选缓冲区。 | [代码](https://github.com/microsoft/RecAI/tree/main/InteRecAgent) |
| [MemRec](https://aclanthology.org/2026.acl-long.2061/) | ACL 2026 | 协同记忆如何提供单个用户历史以外的信息。读记忆构建、检索和相关消融。 | [代码](https://github.com/rutgerswiselab/memrec) |
| [ChainRec](https://arxiv.org/abs/2602.10490) | 2026-02，arXiv | 根据用户情境路由工具链。适合和固定工具顺序对读。 | 论文页 |
| [MACRec](https://arxiv.org/abs/2402.15235) | SIGIR 2024 | 多角色分工与协调。先跟踪同一请求在各角色间传递了哪些信息。 | [代码](https://github.com/wzf2000/MACRec) |
| [Shape Your Feed](https://arxiv.org/abs/2608.06632) | 2026-08，arXiv | 对话指令如何改变个性化 feed，适合读工业场景的接口和评价。 | 论文页 |

### 3. Agent 模拟用户与环境

对应综述 §5 的数据合成、用户模拟与闭环环境。任务条件化的模拟反馈见[近期论文表](#综述之后的论文)中的 SimRec。

| 工作 | 发表或首发 | 阅读重点 | 资源 |
|---|---|---|---|
| [Agent4Rec](https://arxiv.org/abs/2310.10108) | SIGIR 2024 | 画像、记忆和动作如何合成用户行为，模拟偏好怎样验证。 | [代码](https://github.com/LehengTHU/Agent4Rec) |
| [RecoWorld](https://doi.org/10.1145/3774905.3794661) | The Web Conference 2026 Companion | 用户与推荐 Agent 在 feed 中形成的闭环，以及反馈如何影响后续交互。 | 论文页 |
| [RecInter](https://arxiv.org/abs/2505.16429) | 2025，arXiv | 用户和商家 Agent 的行为可以改变环境状态，适合与静态模拟器对照。 | 论文页 |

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
