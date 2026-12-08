# Agentic Rec 与生成式推荐专题阅读

与[综述第 7 页项目索引](survey-page7-projects.md)配套。按系统作用比较这些工作，包括用工具做推荐、在请求或 SID 路径上分配计算，以及改进 SID 表示与搜索。代码列只链接已确认的公开作者资源，未逐个运行。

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

## Agentic GR · 请求路由与 SID 生成

| 论文 | 决策发生的位置 | 作者代码 |
|---|---|---|
| [AGR](https://arxiv.org/abs/2610.26831) | 在生成 SID 时，依据请求与已生成前缀决定是否调用工具、取什么特征、在哪一层消费。 | 未核实 |
| [TwiSTAR](https://arxiv.org/abs/2605.11553) | 请求级路由，在快速 SID 检索、轻量排序和较慢的理由推理之间选择。 | 未核实 |
| [From Interests to Semantic IDs](https://arxiv.org/abs/2609.29983) | 将兴趣假设实际送入检索器，用可验证命中信号给文本推理分配训练信用。 | 未核实 |
| [OneRec-Think](https://arxiv.org/abs/2510.11639) | 先形成文本推理，再生成推荐 SID。 | [OneRec-Think](https://github.com/wangshy31/OneRec-Think) |
| [Evo-Rec](https://arxiv.org/abs/2609.29973) | 训练面向 SID 推荐的文本推理并以推荐结果强化，适合对照推理训练如何影响最终生成。 | [Evo-Rec](https://github.com/mengdanzhu/evo-rec) |

## 相邻 GR · 协同记忆、多模态表示和搜索

| 论文 | 对照问题 | 作者代码 |
|---|---|---|
| [OMEGA](https://arxiv.org/abs/2608.01315) · [ComeIR](https://arxiv.org/abs/2605.11447) | OMEGA 检索协同行为记忆并门控融合，ComeIR 从 SID 表示恢复语义和前缀关系。 | 未核实 |
| [MSCGRec](https://arxiv.org/abs/2602.03713) · [RoFiGR](https://arxiv.org/abs/2610.39470) | 比较多模态内容和协同信号如何进入量化、粗层路由与生成。 | 未核实 |
| [PailitaoMMSearch2.0](https://arxiv.org/abs/2610.36958) | 直接结合查询图像和文本指令生成商品标识，任务是多模态商品搜索。 | 未核实 |
| [PATH（v1 名为 TAAL）](https://arxiv.org/abs/2608.29179v2) · [APAO](https://arxiv.org/abs/2603.02730) | 比较历史条件下的联合前缀训练与针对脆弱前缀的优化，观察目标何时被 beam 剪掉。 | APAO · [代码](https://github.com/yuyq18/APAO) |
| [Beyond the Beam](https://arxiv.org/abs/2609.33745) | 区分目录扩张后的标识修复、beam 外候选补全和搜索停止。 | 未核实 |

## 通用方法背景

- 记忆操作与检索信用可对照 [Memory-R2](https://arxiv.org/abs/2605.21768)、[ReMemR1](https://arxiv.org/abs/2509.23040)、[AgeMem](https://arxiv.org/abs/2601.01885)、[UMA](https://arxiv.org/abs/2602.18493) 和 [MemAgent](https://arxiv.org/abs/2507.02259)。
- 通用工具调用轨迹可对照 [Search-R1](https://arxiv.org/abs/2503.09516) 与 [ReTool](https://arxiv.org/abs/2504.11536)。更广泛的记忆分类与评测见 [Memory in the Age of AI Agents](https://arxiv.org/abs/2512.13564)。
