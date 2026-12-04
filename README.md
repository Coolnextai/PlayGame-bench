# RSIGames-PlayBench

**简体中文** · [English](README.en.md)

用《超级马力欧兄弟》的两套任务比较 15 个模型，也比较同一模型在裸跑、基础 Harness 和加载冻结规则时的表现。

| 评测 | 模型横评 | 框架对比 |
| --- | --- | --- |
| [20 道短任务](benchmarks/smb1/README.md#结果) | 15 个模型各做一遍，Astra 和 Neon 均通过 13/20，单次通过数并列第一。 | 前五名每题最多尝试三次。相对独立重试，Harness 让 Astra 多通过 5 题、Sol 少通过 4 题。共归档 531 次尝试。 |
| [马力欧 1-1 整关](benchmarks/smb1-world-1-1/results.zh-CN.md) | 每个模型在相同的三个起跑时机各跑一次。裸跑均分均为 6.17；基础 Harness 下，Hydrogen 均分最高（18.66），所有模型均未通关。 | 同一 DeepSeek 操作模型在基础 Harness 下为 0/3 通关。使用经十局额外训练得到的 Astra v5 规则后，同关复测 3/3 通关，均分 98.50。跨关收益仍缺同起点的基线对照。 |

![五个模型各做 20 题，比较单次尝试、独立重试与 Harness 的通过题数](docs/media/smb1-v2/top5-zh.svg)

[短任务逐帧记录与代表录像](benchmarks/smb1/README.md#完整录像)

## 马力欧实时整关评测

[跨游戏三档评测标准 v2.0](docs/realtime-protocol-v2.md) · [马力欧动作、计分与审计细则](benchmarks/smb1-world-1-1/protocol.md) · [实验材料与复核缺项](benchmarks/smb1-world-1-1/collection.md)

![15 个模型在基础 Harness 下的三局均分与裸跑基线](docs/media/mario/basic-harness-zh.svg)

[完整榜单与冻结规则复测](benchmarks/smb1-world-1-1/results.zh-CN.md) · [整关 120 局成绩 CSV](benchmarks/smb1-world-1-1/runs.csv) · [整关对照录像](benchmarks/smb1-world-1-1/results.zh-CN.md#代表录像与逐局成绩)

## 离线复核

在本仓库根目录用 Python 3 运行以下命令。两项复核均使用仓库内的记录，无需模型密钥或游戏 ROM。

```sh
python3 benchmarks/smb1/score.py
python3 benchmarks/smb1-world-1-1/score.py
```

短任务评分器按逐帧事件重算通过题数与过程分。整关脚本按位置复算 111 局未通关得分，并按终局帧数与允许的状态奖励核对 9 局通关成绩。整关评测的 [8 段原始录像](benchmarks/smb1-world-1-1/recordings/) 随本仓库提供，短任务录像包由原项目托管。

[模型与框架对照方法](docs/evaluation.md) · [SMB1 v1 历史规范](benchmarks/smb1/archive/smb1-v1.md) · [上游框架与数据版本](https://github.com/Coolnextai/RSIGames-Play/tree/3481dcf1bb54b0976da094a037a2a79cea8b2db5) · [上游代码许可](benchmarks/LICENSE)
