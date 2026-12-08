# RecAct 开发指南

[文档首页](../README.md)

## 一键配置开发环境

安装 Python 3.12 或更新版本后，在仓库根目录执行以下命令。Linux 和 Windows 都可使用。

```bash
python tools/setup_env.py
```

脚本创建或复用项目内的 `.venv`，安装 RecAct，运行单元测试和合成数据评测。需要本机运行冻结模型时，加上 `--model` 安装 PyTorch 和 Transformers。

| 环境 | 激活项目环境 |
|---|---|
| Linux / macOS | `source .venv/bin/activate` |
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |

激活后可运行 `recact evaluate` 复查合成评测。真实数据与模型权重从有权限的运行环境接入。

## 首批数据集

| Amazon Reviews 2023 5-core | 数据集配置 | 训练请求 | 验证请求 | 测试请求 |
|---|---|---:|---:|---:|
| Industrial and Scientific | `amazon2023_industrial_scientific` | 259,992 | 50,985 | 50,985 |
| Musical Instruments | `amazon2023_musical_instruments` | 339,519 | 57,439 | 57,439 |
| Video Games | `amazon2023_video_games` | 530,300 | 94,762 | 94,762 |

从 [McAuley Lab 官方数据源](https://amazon-reviews-2023.github.io/)自动下载指定品类的三份 5-core leave-last-out 划分（含历史）和商品元数据，并校验重建后的缓存。

```bash
recact download amazon2023_video_games
```

使用获准的同版本 SID 文件补齐缓存，再导出真实数据。第二次运行会复用已校验的缓存。

```bash
recact download amazon2023_video_games --sid-file /path/to/processed_sid.sem_ids
recact prepare amazon2023_video_games
```

官方数据源提供交互和元数据。固定 SID 和模型权重通过各自的授权来源获取。已有完整缓存时，可直接运行 `recact prepare amazon2023_video_games --cache-root /path/to/AmazonReviews2023`。切换数据集配置即可处理其余两套。下载缓存和导出结果都放在 Git 忽略的 `data/` 目录，清单记录 SHA-256 和样本数。Demo 默认使用合成排名。

## T5-SID 生成式推荐基线

**[T5-SID](../../src/recact/model/sequential_recommender/t5_sid.py)** 是共享的生成式推荐推理入口。它采用 T5 Encoder–Decoder，层数和隐藏维度由外部模型配置决定。

1. **编码历史**。按顺序把最近的商品映射为 SID，再与用户标记、结束标记一起交给 T5 Encoder。
2. **生成商品 SID**。Decoder 逐位预测下一码，根据全目录的前缀树限制合法延展。每一层累加生成对数概率，保留全局最高的 50 条路径。
3. **输出排名**。把完整 SID 映射回商品 ID，输出按累计分数排序的商品。同一份排名可以直接交给共享评测器，也可以作为 Agent 的初始候选。

运行 `python tools/setup_env.py --model` 安装推理依赖。准备自己的 T5-SID 权重与目录匹配的 [模型资产](../reference/protocol.md#t5-sid-模型资产)，再用下面的命令跑一条 Video Games 验证请求。去掉 `--limit` 即可生成完整验证排名。

```bash
recact predict --config configs/experiment/t5_sid_video_games.yaml --asset-root "/path/to/t5-sid-assets" --device cpu --limit 1 --output runs/t5_sid/smoke.jsonl
```

完整排名写入 [实验配置](../../configs/experiment/t5_sid_video_games.yaml) 对应的路径后，运行 `recact evaluate --config configs/experiment/t5_sid_video_games.yaml`。

## 开发一个 Agent 项目

1. **确定 Agent 做什么**。在 `projects/<项目名>/` 写下任务、可见输入、工具预算和回退条件。先选一个明确的动作，例如在两个候选接近时查一次商品属性。
2. **接入请求和证据**。用数据集导出的 `requests.jsonl` 和 `items.jsonl`，让工具回执记录来源、耗时和可核验的事实。评价标签由评测器单独读取。
3. **先跑一个配对样例**。保留冻结基线的候选和排序，记录 Agent 查了什么、采用或拒绝了什么、具体交换了哪些商品。方法输出每条请求的 `request_id` 和按序排列的商品 ID 列表 `items`。
4. **在同一批请求上比较**。在 `configs/experiment/` 登记基线与 Agent 输出，使用相同目录和划分。主报 NDCG@10、Recall@10、原基线命中损失和实际工具调用量。主张主动查询有效时，再加入同预算固定读取对照。
5. **提交 PR**。用 [贡献指南](../../CONTRIBUTING.md)的流程提交实现、运行命令和结果，方便队友复算。
