# RecAct

**RecAct 是面向 Agentic Recommendation 的研究框架。** 它为不同项目提供共用的数据处理、推荐基线和评测协议，支持研究如何用 Agent 增强现有推荐器、如何由 Agent 直接做推荐，以及如何用 Agent 模拟用户反馈。

第一次使用可先跑合成评测，再按 [数据与评价协议](docs/protocol.md) 接入真实数据。课题与组会阅读从 [Agentic Rec 论文索引](docs/agentic-rec-papers.md) 开始。

## 仓库结构

| 目录 | 用途 |
|---|---|
| [configs/dataset](configs/dataset/) | 数据集注册、协议、计数与输入哈希 |
| [configs/experiment](configs/experiment/) | 评价划分、对照组与指标 |
| [configs/model](configs/model/) | 模型配置 |
| [src/recact/data](src/recact/data/) | 数据预处理与目录、请求、标签导出 |
| [src/recact/model](src/recact/model/) | 可运行的模型基线 |
| [src/recact/evaluation.py](src/recact/evaluation.py) | 共享配对离线评价 |
| [tools](tools/) | 环境配置脚本 |
| [docs](docs/) | 数据协议和团队课题地图 |
| [Agentic Rec 论文索引](docs/agentic-rec-papers.md) | 综述分类、近期论文与组会阅读路线 |

## 一键配置开发环境

安装 Python 3.12 或更新版本后，在仓库根目录执行以下命令。Linux 和 Windows 都可使用。

```bash
python tools/setup_env.py
```

脚本创建或复用项目内的 `.venv`，安装 RecAct，运行单元测试和合成数据评测。需要本机运行冻结模型时，加上 `--model` 安装 PyTorch 和 Transformers。真实数据与模型权重从有权限的运行环境接入。激活虚拟环境后即可使用 `recact` 命令。

## 首批数据集

| Amazon Reviews 2023 5-core | 数据集配置 | 训练请求 | 验证请求 | 测试请求 |
|---|---|---:|---:|---:|
| Industrial and Scientific | `amazon2023_industrial_scientific` | 259,992 | 50,985 | 50,985 |
| Musical Instruments | `amazon2023_musical_instruments` | 339,519 | 57,439 | 57,439 |
| Video Games | `amazon2023_video_games` | 530,300 | 94,762 | 94,762 |

```bash
recact prepare amazon2023_video_games --cache-root /path/to/CoLaGR/cache/AmazonReviews2023
```

切换数据集配置即可处理其余两套。输出落在忽略的 `data/<dataset>/`，清单记录源文件、输出文件的 SHA-256 和样本数。Demo 默认使用合成排名。

## T5-SID 生成式推荐基线

**[T5-SID](src/recact/model/sequential_recommender/t5_sid.py)** 是共享的生成式推荐推理入口。它采用 T5 Encoder–Decoder，层数和隐藏维度由外部模型配置决定。

1. **编码历史**。按顺序把最近的商品映射为 SID，再与用户标记、结束标记一起交给 T5 Encoder。
2. **生成商品 SID**。Decoder 逐位预测下一码，根据全目录的前缀树限制合法延展。每一层累加生成对数概率，保留全局最高的 50 条路径。
3. **输出排名**。把完整 SID 映射回商品 ID，输出按累计分数排序的商品。同一份排名可以直接交给共享评测器，也可以作为 Agent 的初始候选。

运行 `python tools/setup_env.py --model` 安装推理依赖。准备自己的 T5-SID 权重与目录匹配的 [模型资产](docs/protocol.md#t5-sid-模型资产)，再用下面的命令跑一条 Video Games 验证请求。去掉 `--limit` 即可生成完整验证排名。

```bash
python -m recact.cli predict --config configs/experiment/t5_sid_video_games.yaml \
  --asset-root /path/to/t5-sid-assets \
  --device cpu --limit 1 --output runs/t5_sid/smoke.jsonl
```

完整排名写入 [实验配置](configs/experiment/t5_sid_video_games.yaml) 对应的路径后，运行 `recact evaluate --config configs/experiment/t5_sid_video_games.yaml`。

## 开发一个 Agent 项目

1. **确定 Agent 做什么**。在 `projects/<项目名>/` 写下任务、可见输入、工具预算和回退条件。先选一个明确的动作，例如在两个候选接近时查一次商品属性。
2. **接入请求和证据**。用数据集导出的 `requests.jsonl` 和 `items.jsonl`，让工具回执记录来源、耗时和可核验的事实。评价标签由评测器单独读取。
3. **先跑一个配对样例**。保留冻结基线的候选和排序，记录 Agent 查了什么、采用或拒绝了什么、具体交换了哪些商品。方法输出每条请求的 `request_id` 和按序排列的商品 ID 列表 `items`。
4. **在同一批请求上比较**。在 `configs/experiment/` 登记基线与 Agent 输出，使用相同目录和划分。主报 NDCG@10、Recall@10、原基线命中损失和实际工具调用量。主张主动查询有效时，再加入同预算固定读取对照。
5. **提交 PR**。用 [贡献指南](CONTRIBUTING.md) 的流程提交实现、运行命令和结果，方便队友复算。

## 论文参考成绩

下表节选 Hou 等人（2026）表 1，列出其 Amazon Reviews 2023 实验中各方法的 Recall@10 和 NDCG@10。表内为原作者报告值，采用其验证集选择的超参数与 beam 宽度。RecAct 的 T5-SID 基线和 Agent 实验使用各自锁定的协议。 [原文表 1](https://arxiv.org/html/2605.06331v1#S5.T1)

| 论文方法 | Instruments R@10 | N@10 | Scientific R@10 | N@10 | Games R@10 | N@10 |
|---|---:|---:|---:|---:|---:|---:|
| SASRec | 0.0523 | 0.0274 | 0.0412 | 0.0199 | 0.0847 | 0.0438 |
| TIGER | 0.0564 | 0.0306 | 0.0422 | 0.0226 | 0.0868 | 0.0467 |
| ActionPiece | 0.0615 | 0.0318 | 0.0452 | 0.0236 | 0.0927 | 0.0490 |
| PSID | 0.0602 | 0.0325 | 0.0445 | 0.0235 | 0.0939 | 0.0500 |
| Latte | 0.0618 | 0.0331 | 0.0470 | 0.0249 | 0.0958 | 0.0515 |

开始协作见 [团队分工](docs/roadmap.md)、[数据与评价协议](docs/protocol.md)、[PR 流程](CONTRIBUTING.md) 和 [第三方许可](licenses/LATTE-MIT.txt)。维护人 `@Eren0722`。
