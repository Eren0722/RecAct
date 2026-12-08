# RecAct

面向 Agentic Recommendation 的研究框架，为课题组提供共享的数据处理、T5-SID 推理接口和配对评测。

**[选题分类](#选题分类) · [按综述找代码](docs/survey-page7-projects.md) · [开发指南](docs/getting-started.md)**

## 选题分类

### 自治程度（LoA）

```mermaid
flowchart LR
    L0["L0 被动排序"] --> L1["L1 对话推荐"] --> L2["L2 检索增强"] --> L3["L3 工具调用"]
    L3 --> L4["L4 单 Agent 规划"] --> L5["L5 多 Agent 协作"] -.-> L6["L6 Agent 社会（概念）"]
```

综述重点讨论 L2–L5。图据 Lin 等人的综述整理。[原文图 1](https://arxiv.org/html/2607.04433v1#S1.F1)

### 研究方向分类树

```mermaid
flowchart LR
    R["Agentic Rec"] --> A["§3 辅助推荐"]
    R --> B["§4 Agent 主导推荐"]
    R --> C["§5 Agent 模拟"]
    R --> D["§6 评价与基准"]
    A --> A2["L2 检索增强 · 用途、内容、流程"]
    A --> A3["L3 工具驱动 · 推荐、外部信息、属性、多模态"]
    A --> A4["L4 规划辅助 · 交互、表示、排序"]
    B --> B4["L4 单 Agent · 画像、记忆、工具、工作流、优化"]
    B --> B5["L5 多 Agent · 角色与协调、通信、优化"]
    C --> C1["数据合成 · 用户模拟 · 多 Agent 环境"]
    D --> D1["推荐质量 · 输出质量 · 行动轨迹"]
    D --> D2["模拟有效性 · 下游效用"]
```

分类树据综述整理。选题时先确定 Agent 的角色，再明确它能自主做哪些动作。[原文图 3（PDF 第 7 页）](https://arxiv.org/pdf/2607.04433v1#page=7)

### 入门论文与公开代码

首页按[综述的角色与自治程度](https://arxiv.org/html/2607.04433v1#S2.SS3)和表 3–5 整理。每行选列有公开代码的入门论文，全部分类行及代表作见[综述原表分类](docs/survey-taxonomy.md)。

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

[综述全部参考文献](docs/survey-bibliography.md) · [综述之后的论文](docs/agentic-rec-papers.md#综述之后的论文) · [Agentic Rec / GR 专题](docs/agentic-gr-reading.md) · [论文代码索引](docs/agentic-rec-papers.md#论文代码索引)

## 快速开始

在 Python 3.12+ 环境中，从仓库根目录执行：

~~~bash
python tools/setup_env.py
~~~

脚本会创建项目环境并运行测试和合成评测。真实数据、T5-SID 和新 Agent 接入见[开发指南](docs/getting-started.md)及[数据协议](docs/protocol.md)。组内协作见[贡献指南](CONTRIBUTING.md)和[课题分工](docs/roadmap.md)。

[论文参考成绩](docs/paper-results.md) · [第三方许可](licenses/LATTE-MIT.txt)
