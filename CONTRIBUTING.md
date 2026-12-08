# 贡献方式

从公开仓库 [Eren0722/RecAct](https://github.com/Eren0722/RecAct) Fork 到个人 GitHub 账号。以 `main` 为基线在 Fork 内建分支，完成后向上游的 `main` 提 PR。服务器工作副本供维护和复现使用，团队改动经 GitHub PR 提交，由维护者 [@Eren0722](https://github.com/Eren0722) 审阅并合并。

先按 [研究分工](docs/roadmap.md) 登记问题、负责人和首轮对照。方法放到 `projects/<project>/`，共享数据适配、配置和评价接口放在对应公共目录。新方法用原 catalog ID 写 `request_id` 和 `items`，让共享 evaluator 读取结果。PR 带上数据协议、对照组、资产来源、运行命令、指标及 CPU 检查。

确认数据与外部代码的使用范围，保留上游版权声明。Git 中只提交代码、合成示例、配置与已获准分享的汇总。数据、密钥、模型权重、私有标签和逐请求结果留在受控存储。

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
recact evaluate
```
