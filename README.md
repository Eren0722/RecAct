# RecAct

面向 Agentic Recommendation 的研究框架，为课题组提供共享的数据处理、T5-SID 推理接口和配对评测。

**[选题分类](#选题分类) · [论文与公开代码](docs/agentic-rec-papers.md#论文代码索引) · [开发指南](docs/getting-started.md)**

## 选题分类

按 Lin 等人的综述整理。[表 3](https://arxiv.org/html/2607.04433#S3.T3) 用于细分推荐辅助，[表 4](https://arxiv.org/html/2607.04433#S4.T4) 用于细分记忆。表末并列列出综述其他章节的方向，便于按课题选择入口。

| 综述出处 | 方向 | 细分方向 | 入门论文 |
|---|---|---|---|
| 表 3 · 检索增强 | 检索用途 | 补充偏好线索、补充商品事实、扩展请求上下文 | iAgent、AgentCF、ARAG |
| 表 3 · 检索增强 | 检索内容 | 用户信息、商品语义、外部辅助知识 | InteRecAgent、AgentCF++、ARAG |
| 表 3 · 检索增强 | 检索流程 | 从粗到细、迭代后反思、多来源融合 | InteRecAgent、iAgent、AgentCF++ |
| 表 3 · 工具驱动 | 工具类型 | 召回／排序、外部搜索／知识、属性与约束、多模态工具 | ToolRec、InteRecAgent、iAgent |
| 表 3 · 规划辅助 | 交互规划 | 读后修订行动计划、根据用户预期调整 | InteRecAgent、ECPO |
| 表 3 · 规划辅助 | 表示规划 | 丰富用户与商品的语义表示、跨域迁移 | AgentCF、AgentCF++ |
| 表 3 · 规划辅助 | 排序规划 | 推理式重排、以反思更新推荐策略 | MoRE、Re2LLM |
| 表 4 · 记忆 | Memory | 工作记忆、情节记忆、语义记忆 | InteRecAgent、PUMA、MemRec |
| §4.2–4.3 | Agent 主导推荐 | 单 Agent 决策、多 Agent 分工与通信 | InteRecAgent、MACRec |
| §5.2 | Agent 模拟 | 数据合成、用户模拟、闭环环境 | Agent4Rec、RecoWorld、RecInter |

综述另有[角色与自治程度两条轴](https://arxiv.org/html/2607.04433#S2.SS3)。选题时可以按上表选组件，再说明 Agent 是在**辅助推荐、主导推荐，还是模拟用户或环境**。代码入口和近期工作见[论文索引](docs/agentic-rec-papers.md)，评测设计见[综述 §6](https://arxiv.org/html/2607.04433#S6)。

## 快速开始

在 Python 3.12+ 环境中，从仓库根目录执行：

~~~bash
python tools/setup_env.py
~~~

脚本会创建项目环境并运行测试和合成评测。真实数据、T5-SID 和新 Agent 接入见[开发指南](docs/getting-started.md)及[数据协议](docs/protocol.md)。组内协作见[贡献指南](CONTRIBUTING.md)和[课题分工](docs/roadmap.md)。

[论文参考成绩](docs/paper-results.md) · [第三方许可](licenses/LATTE-MIT.txt)
