# 贡献方式

外部贡献者从 [Eren0722/RecAct](https://github.com/Eren0722/RecAct) fork 后创建分支。已有写权限的协作者也可以在 RecAct 内创建工作分支。所有提交通过 PR 进入 `main`，协作者的 PR 由代码所有者 [@Eren0722](https://github.com/Eren0722) 审核。仓库所有者可以通过 PR 合并自己的改动，`main` 禁止直接推送。服务器工作副本用于复现已合并版本。

## 提交研究改动

先按 [研究分工](docs/guides/roadmap.md) 登记问题、负责人和首轮对照。方法放到 `projects/<project>/`，共享数据适配、配置和评测接口放在对应公共目录。输出沿用 [数据与评测约定](docs/reference/protocol.md)，以 `request_id` 标识请求，`items` 使用原始商品目录 ID。PR 应附上数据协议、对照组、资产来源、运行命令、指标及 CPU 检查结果。

确认数据与外部代码的使用范围，保留上游版权声明。Git 中只提交代码、合成示例、配置与已获准分享的汇总。数据、密钥、模型权重、私有标签和逐请求结果留在受控存储。

## 本地检查

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
recact evaluate
```
