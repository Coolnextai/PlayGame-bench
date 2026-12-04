# RSIGames-PlayBench

**简体中文** · [English](README.en.md)

PlayBench 用 NES《超级马力欧兄弟》1-1 整关评测 AI 智能体的实时操作能力。主榜固定单局控制框架（基础 Harness），比较不同模型在相同起跑时机能走多远、能否夺旗。[World 1-1 v1.0 评测规范](benchmarks/world-1-1/SPEC.md)

## 1-1 整关主榜

游戏以 45 Hz 持续运行，每局一条命。模型从 X=40 起步，目标是 X=3161 的旗杆。每个模型在三个固定起点相位各跑一局，按三局平均得分排序，同时报告通关数和每局成绩。

在已记录的 15 个模型中，基础 Harness 均分为 **10.10～18.66**；`gemini-4-hydrogen` 均分最高。45 局均未通关。第 3～5 名只相差 0.04 分，三局样本不足以区分这些模型的能力。

![15 个模型的基础 Harness 三局成绩和均分，虚线为裸跑基线](docs/media/mario/basic-harness-zh.svg)

[完整结果](benchmarks/world-1-1/README.md#results) · [120 局记录](benchmarks/world-1-1/runs.csv) · [代表录像](benchmarks/world-1-1/README.md#media)

## 诊断赛道

裸跑时模型直接选动作，45 局均在第一只栗子怪处结束。学习赛道固定局内操作者，比较不同训练预算下冻结规则的表现。要估计规则本身的收益，还缺等量练习且关闭规则提取的对照；要判断跨关收益，还需补齐 1-2 同起点基线。[冻结规则复测](benchmarks/world-1-1/README.md#frozen-retests) · [实验局限](benchmarks/world-1-1/README.md#limitations)

## 离线复核

从仓库根目录运行。评分器只用 Python 3 标准库，无需 ROM 或模型密钥。

```sh
python3 benchmarks/world-1-1/score.py
```

111 局未通关成绩可由最远位置复算。9 局通关成绩可核对终局帧数与合法奖励是否相容，独立核验状态分仍需受伤记录和终局形态。复跑模型还需原运行器、固定版本的基础 Harness 和完整提示词。[数据字段（英文）](benchmarks/world-1-1/FIELDS.md) · [提交与复核流程](CONTRIBUTING.md)

[通用评测方法](docs/methodology.md) · [术语与版本](docs/glossary.md) · [历史评测](archive/README.md) · [上游框架](https://github.com/Coolnextai/RSIGames-Play) · [上游代码许可](benchmarks/LICENSE)
