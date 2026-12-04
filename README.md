# RSIGames-PlayBench

**简体中文** · [English](README.en.md)

在《超级马力欧兄弟》中，模型能完成哪些操作？给它相同的重试机会，或让它从过去的失败中学习，成绩又会怎样变化？PlayBench 用两套实验回答这些问题，提供逐次记录、录像和离线判分器。

**裸跑**由模型直接选动作。短任务 **Harness** 加入子目标、卡顿自检和失败反思；整关的**基础 Harness** 在首次遇险时交还控制权，并在等待时允许原地防守。**冻结规则**是训练结束后固定、复测时只读的控制规则。[术语与版本](docs/glossary.md)

## 短任务（smb1-v2）

15 个模型各做 20 道公开题，覆盖跳跃、避险、指令遵循、多步规划和失误恢复。

- 单次裸跑最高通过 13/20 题，`gpt-6.2-astra` 与 `gemini-4-neon` 并列。
- 前五名每题最多尝试三次。与独立重试相比，Harness 令 `gpt-6.2-astra` 多通过 5 题，`gpt-6.2-sol` 少通过 4 题。

![前五名模型在单次裸跑、独立重试与 Harness 下的通过题数](docs/media/smb1-v2/top5-zh.svg)

[完整结果与方法](benchmarks/short-tasks/README.md) · [录像展示](benchmarks/short-tasks/gallery.md) · [531 次尝试的逐帧记录](benchmarks/short-tasks/results/2026-12-02/attempts.jsonl.gz)

## 1-1 整关

游戏以 45 Hz 运行，每局一条命。各模型使用相同的三个起跑时机。

- 45 局裸跑全部止于第一只栗子怪，得 6.17 分。
- 基础 Harness 的模型均分为 10.10～18.66，`gemini-4-hydrogen` 最高，所有模型均未通关。
- `deepseek-v4.1-flash-1017` 使用基础 Harness 时为 0/3 通关。加载 `gpt-6.2-astra` 修订的 v5 冻结规则后，同关复测 3/3 通关，均分 98.50。

> 规则组额外训练了 10 局。要估计规则提取本身的收益，还缺等量练习、关闭规则提取的对照。1-2 跨关测试也缺同起点的基础 Harness 对照。[实验局限](benchmarks/world-1-1/README.md#limitations)

![15 个模型的基础 Harness 均分与裸跑基线](docs/media/mario/basic-harness-zh.svg)

[完整结果与方法](benchmarks/world-1-1/README.md) · [三档通用标准](docs/realtime-protocol-v2.md) · [马力欧细则](benchmarks/world-1-1/protocol.md) · [120 局成绩 CSV](benchmarks/world-1-1/runs.csv)

## 离线复核

在仓库根目录运行，只需 Make 和 Python 3 标准库，无需模型密钥或 ROM。也可在两个评测页找到各自的 Python 命令。

```sh
make verify
make test
```

短任务按逐帧事件复算。整关的 111 局未通关得分可从最远位置复算，9 局通关得分可用终局帧数和允许的状态奖励核对。

[评测方法](docs/methodology.md) · [参与方式](CONTRIBUTING.md) · [v1 历史提案](archive/smb1-v1/README.md) · [上游框架与数据版本](https://github.com/Coolnextai/RSIGames-Play/tree/3481dcf1bb54b0976da094a037a2a79cea8b2db5) · [上游代码许可](benchmarks/LICENSE)
