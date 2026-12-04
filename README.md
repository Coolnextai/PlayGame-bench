<div align="center">

# RSIGames-PlayBench：AI 能不能自己把游戏越玩越好？

[![Models: 15](https://img.shields.io/badge/Models-15-38678a)](benchmarks/world-1-1/README.md#results) [![Runs: 120](https://img.shields.io/badge/Runs-120-467560)](benchmarks/world-1-1/runs.csv) [![Code: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-38678a)](LICENSE) [![Docs and data: CC BY 4.0](https://img.shields.io/badge/Docs_%26_data-CC_BY_4.0-776b55)](LICENSE)

[English](README.en.md) · **简体中文**

</div>

[![从 Hydrogen 基础档 s1 的实机录像拼接而成的 1-1 关卡全景，点击观看该局录像。](docs/media/mario/world-1-1-panorama.png)](https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/hydrogen-basic-1-1-s1.mp4)

PlayBench 是一套递归自我改进（RSI）游戏评测：AI 在实时游戏中失败、复盘、改写自己的控制规则，再用冻结后的规则在新起点上接受检验。第一站：《超级马力欧兄弟》。

PlayBench 用 NES《超级马力欧兄弟》1-1 整关评测 AI 智能体的实时操作能力。主榜固定单局控制框架（基础 Harness），比较不同模型在相同起跑时机能走多远、能否夺旗。

## 1-1 整关主榜

游戏以 45 Hz 连续运行，每局一条命。15 个模型各跑三个固定起点，45 局均未夺旗。按三局平均推进距离看，仅 gemini-4-hydrogen 越过全程的 25%（26.66%），其余 14 个模型都在关卡的前四分之一。三局均分为 **10.10～18.66**。

![15 个模型在三个起跑时机的得分。菱形表示均分，虚线表示裸跑基线。](docs/media/mario/basic-harness-zh.svg)

[按推进分档查看成绩](benchmarks/world-1-1/README.md#results) · [逐局数据](benchmarks/world-1-1/runs.csv) · [历史实验符合情况](benchmarks/world-1-1/conformance-2026-12-03.md)

## 诊断赛道

下面三局都由 DeepSeek 操作，都从 1-1 的 s1 起跑。动图各取一段关键时刻。裸跑和基础档的控制逻辑、按键时长与组合动作都有差别；第三局还使用了 Astra 经十局训练后冻结的规则。要量出规则本身的收益，仍需同样练习十局、关闭规则提取的对照。

| 裸跑 · 6.17 分 | 基础 Harness · 8.86 分 | Astra 十轮冻结规则 · 98.50 分 |
| --- | --- | --- |
| ![DeepSeek · 6.17](docs/media/world-1-1/bare-deepseek-v4.1-flash-1017-s1.gif) | ![DeepSeek · 8.86](docs/media/world-1-1/basic-deepseek-v4.1-flash-1017-s1.gif) | ![DeepSeek + Astra · 98.50](docs/media/world-1-1/learning-gpt-6.2-astra-freeze-10-1-1-s1.gif) |

[冻结规则复测](benchmarks/world-1-1/README.md#frozen-retests)

### 浏览 120 局实机片段

| 裸跑 | 基础 Harness · 主榜 | 学习与冻结复测 |
| --- | --- | --- |
| [45 局 GIF](benchmarks/world-1-1/replays/bare.md) · 直接选动作 | [45 局 GIF](benchmarks/world-1-1/replays/basic.md) · 单局控制 | [30 局 GIF](benchmarks/world-1-1/replays/learning.md) · 训练与留出起点 |

<a id="verify"></a>

## 离线复核

从仓库根目录运行。评分器只用 Python 3 标准库，无需 ROM 或模型密钥。

```sh
python3 benchmarks/world-1-1/score.py
```

111 局未通关成绩可由最远位置复算。9 局通关成绩可核对终局帧数与合法奖励是否相容，独立核验状态分仍需受伤记录和终局形态。复跑模型还需原运行器、固定版本的基础 Harness 和完整提示词。[数据字段（英文）](benchmarks/world-1-1/FIELDS.md) · [提交与复核流程](CONTRIBUTING.md)

[通用评测方法](docs/methodology.md) · [术语与版本](docs/glossary.md) · [历史评测](archive/README.md) · [上游框架](https://github.com/Coolnextai/RSIGames-Play) · [上游代码许可](benchmarks/LICENSE)

自有代码采用 Apache-2.0，原创文档与数据采用 CC BY 4.0。GIF 与 MP4 中的游戏画面权利归原权利人，供评测展示与复核使用。仓库不分发 ROM。[许可与署名](LICENSE) · [后续计划](ROADMAP.md)
