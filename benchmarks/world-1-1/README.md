<div align="center">

# 1-1 整关

**简体中文** · [English](README.en.md)

[主榜](#results) · [冻结复测](#frozen-retests) · [实验局限](#limitations) · [实机录像](#media)

</div>

2026-12-03 的整关实验比较了 15 个模型的单局操作，并用同一局内操作模型复测两种学习层生成的规则。 [新提交规范 v1.0.1](SPEC.md)

<a id="results"></a>

## 结果

45 局裸跑全部停在第一只栗子怪（X=315，6.17 分），这条地板基线无法区分模型。基础 Harness 共 **0/45** 局通关。只有 gemini-4-hydrogen 的平均推进达到关卡的 25%。图中空心点表示单局得分，菱形表示三局均分。

![各模型三局得分与均分](../../docs/media/mario/basic-harness-zh.svg)

从 X=40 到旗杆 X=3161，每 25% 距离划一档，取**三局未舍入推进比例的平均值**确定分档。档内按模型名排列。这三个固定起跑时机只反映本组实测表现。

| 推进档 | 局内模型 | 平均推进 | 平均最远 X | 均分 | s1 / s2 / s3 | 分数范围 | 通关 |
| --- | --- | ---: | ---: | ---: | --- | --- | ---: |
| Q2 | gemini-4-hydrogen | 26.66% | 872 | 18.66 | 19.27 / 18.46 / 18.26 | 18.26–19.27 | 0/3 |
| Q1 | claude-opus-5-5 | 15.25% | 516 | 10.68 | 8.86 / 10.72 / 12.45 | 8.86–12.45 | 0/3 |
| Q1 | claude-sonnet-5-5 | 16.70% | 561 | 11.69 | 13.73 / 12.49 / 8.86 | 8.86–13.73 | 0/3 |
| Q1 | deepseek-v4.1-flash-1017 | 18.84% | 628 | 13.19 | 8.86 / 15.36 / 15.34 | 8.86–15.36 | 0/3 |
| Q1 | gemini-4-carbon | 22.45% | 741 | 15.71 | 15.70 / 15.70 / 15.74 | 15.70–15.74 | 0/3 |
| Q1 | gemini-4-neon | 24.21% | 796 | 16.95 | 19.27 / 15.79 / 15.79 | 15.79–19.27 | 0/3 |
| Q1 | glm-5.4-or | 14.64% | 497 | 10.25 | 9.46 / 8.86 / 12.43 | 8.86–12.43 | 0/3 |
| Q1 | gpt-6.1-terra | 20.72% | 687 | 14.50 | 12.47 / 15.34 / 15.70 | 12.47–15.70 | 0/3 |
| Q1 | gpt-6.2-astra | 22.43% | 740 | 15.70 | 15.34 / 16.06 / 15.70 | 15.34–16.06 | 0/3 |
| Q1 | gpt-6.2-sol | 22.39% | 739 | 15.67 | 15.32 / 15.70 / 15.99 | 15.32–15.99 | 0/3 |
| Q1 | grok-4.7 | 17.58% | 589 | 12.31 | 12.45 / 9.15 / 15.32 | 9.15–15.32 | 0/3 |
| Q1 | kimi-k3.1-pro | 19.96% | 663 | 13.97 | 15.74 / 12.45 / 13.73 | 12.45–15.74 | 0/3 |
| Q1 | minimax-m3.1-flash | 14.42% | 490 | 10.10 | 8.93 / 8.93 / 12.43 | 8.93–12.43 | 0/3 |
| Q1 | qwen4-max | 17.61% | 590 | 12.33 | 12.47 / 15.32 / 9.20 | 9.20–15.32 | 0/3 |
| Q1 | step-5 | 20.52% | 680 | 14.36 | 12.45 / 15.32 / 15.32 | 12.45–15.32 | 0/3 |

<a id="frozen-retests"></a>

### 冻结规则后的复测

**局内操作模型同为 `deepseek-v4.1-flash-1017`。使用基础 Harness 时，DeepSeek 均分 13.19，0/3 通关。加载 Astra 经十轮学习修订的规则（ckpt-r10）后，DeepSeek 均分 98.50，3/3 通关。** 这 85.31 分的差额包含额外十局训练。按相同的五轮学习预算比较，DeepSeek 使用 Neon 规则时均分 67.09，使用 Astra 规则时均分 40.04，两组均为 0/3。所有配置都在 s1–s3 三个起跑时机上复测。

![DeepSeek 基础 Harness 基线 13.19。冻结后三局同关复测：五轮 Neon 67.09 分、0/3 通关，五轮 Astra 40.04 分、0/3 通关，十轮 Astra 98.50 分、3/3 通关。](../../docs/media/mario/learning-layer-zh.svg)

| 学习层模型 | 学习轮数 · 冻结截点 | 同关三局得分（s1 / s2 / s3） | 同关通关 | 跨关均分（2 局） |
| --- | ---: | --- | ---: | ---: |
| DeepSeek 基础 Harness（无学习规则） | 0 | 8.86 / 15.36 / 15.34 | 0/3 | 待测 |
| gemini-4-neon | 5 · `ckpt-r5` | 67.24 / 67.02 / 67.02 | 0/3 | 19.91 |
| gpt-6.2-astra | 5 · `ckpt-r5` | 40.04 / 40.04 / 40.04 | 0/3 | 19.76 |
| gpt-6.2-astra | 10 · `ckpt-r10` | 98.50 / 98.50 / 98.50 | 3/3 | 19.76 |

同关复测中，两个 Astra 版本各自的三局得分完全相同，Neon 版本三局仅相差 0.22 分。这三个起跑时机下的结果一致性较高，更广泛起点上的稳定性仍需验证。

跨关留出测试使用预热 13、37 帧的两个起点，三个版本均未通关。DeepSeek 在相同起点上使用基础 Harness 的对照尚缺，因此规则在新关卡上的收益方向仍未知。

<a id="method"></a>

## 方法

本组数据来自独立的 `gameagent / learning-layer-v2` 马力欧实验。SMB1 运行器通过 `gym-super-mario-bros` 和 `nes-py` 以 45 帧/秒连续运行。每局一条命，从 X=40 出发，目标是 X=3161 的旗杆。裸跑和基础 Harness 使用相同的三个起跑时机。

裸跑时，模型读取当前状态并选择一个固定帧数的动作。基础 Harness 会在首次遇险时把控制权交还模型，并在等待决策时允许原地防守。每局结束即清空动作记录。与裸跑相比，基础档还改变了按键时长和大跳组合，S₁ − S₀ 衡量整套配置的分差。

三个起跑时机分别预热 11、29、47 帧。未通关按最远有效推进比例乘以 70 计分，最高 69.9 分。通关得 80 分，另加状态分（最多 5 分）和速度分（最多 15 分）。表中单局分数来自逐局 CSV，保留两位小数。模型标识沿用原始成绩汇总，逐局调用日期和更细的服务端版本未随索引发布。

[通用三档标准](../../docs/realtime-protocol-v2.md) · [关卡、动作与计分细则](SPEC.md) · [学习轮次与录像来源](collection.md)

<a id="limitations"></a>

## 局限

[12 月 3 日实验的逐项符合情况](conformance-2026-12-03.md) · [后续计划](../../ROADMAP.md)

- 仓库提供逐局索引、计分核验脚本和代表录像的下载链接。独立实验的原运行器、基础 Harness、规则修订源码及逐帧操作日志尚待公开。报告记录了配对回放与冻结复测，现有材料不足以核验框架图中的反例收窄和维护者审核。
- 逐局记录缺少平均决策延迟和首个有效按键的物理帧号，无法据此判断裸跑失败是否由模型响应速度导致。
- 每个模型每档只有三局，细小的均分差异不足以判断能力高低。
- 学习组额外获得 5 或 10 局训练。要单独估计规则的贡献，还缺一组给予基础 Harness 同样 10 局练习机会、关闭规则提取的对照。
- 跨关测试还缺 DeepSeek 使用基础 Harness、分别预热 13 和 37 帧的两局对照。

<a id="verify"></a>

## 复核

从仓库根目录运行。脚本按位置复算 111 局未通关成绩，按终局帧数与合法状态奖励核对 9 局通关成绩。独立验证状态奖励仍需受伤记录与终局形态。

```sh
python3 benchmarks/world-1-1/score.py --bands
```

<a id="media"></a>

## 数据与录像

下表的八段 GIF 来自已公开的代表录像。每段最长四秒，分数为整局成绩。点击动图可播放或下载完整 MP4。

<table width="100%">
<thead><tr><th>实机片段 A</th><th>实机片段 B</th><th>观察要点</th></tr></thead>
<tbody>
<tr>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-bare-1-1-s1.mp4"><img src="../../docs/media/world-1-1/bare-gpt-6.2-astra-s1.gif" width="100%" alt="Astra · 裸跑 · 6.17"></a><br>
<strong>Astra · 裸跑</strong><br>6.17 分 · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-bare-1-1-s1.mp4">MP4</a>
</td>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-basic-1-1-s1.mp4"><img src="../../docs/media/world-1-1/basic-gpt-6.2-astra-s1.gif" width="100%" alt="Astra · 基础 Harness · 15.34"></a><br>
<strong>Astra · 基础 Harness</strong><br>15.34 分 · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-basic-1-1-s1.mp4">MP4</a>
</td>
<td width="40%"><strong>同一模型、同一起点</strong><br>两局均为 1-1 的 s1。Astra 裸跑到 X=315，基础档到 X=724。</td>
</tr>
<tr>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/hydrogen-basic-1-1-s1.mp4"><img src="../../docs/media/world-1-1/basic-gemini-4-hydrogen-s1.gif" width="100%" alt="Hydrogen · 基础 Harness · 19.27"></a><br>
<strong>Hydrogen · 基础 Harness</strong><br>19.27 分 · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/hydrogen-basic-1-1-s1.mp4">MP4</a>
</td>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-5-training-1-1.mp4"><img src="../../docs/media/world-1-1/learning-gpt-6.2-astra-train-5.gif" width="100%" alt="Astra v4 · 第 5 轮训练 · 98.50"></a><br>
<strong>Astra v4 · 第 5 轮训练</strong><br>98.50 分 · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-5-training-1-1.mp4">MP4</a>
</td>
<td width="40%"><strong>主榜与训练样例</strong><br>左侧是基础 Harness 均分最高模型的 s1。右侧是 DeepSeek 使用 Astra 规则首次训练夺旗。训练局单列。</td>
</tr>
<tr>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/neon-learning-5-blind-1-1-s1.mp4"><img src="../../docs/media/world-1-1/learning-gemini-4-neon-freeze-5-1-1-s1.gif" width="100%" alt="Neon ckpt-r5 · 冻结复测 · 67.24"></a><br>
<strong>Neon ckpt-r5 · 冻结复测</strong><br>67.24 分 · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/neon-learning-5-blind-1-1-s1.mp4">MP4</a>
</td>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-5-blind-1-1-s1.mp4"><img src="../../docs/media/world-1-1/learning-gpt-6.2-astra-freeze-5-1-1-s1.gif" width="100%" alt="Astra ckpt-r5 · 冻结复测 · 40.04"></a><br>
<strong>Astra ckpt-r5 · 冻结复测</strong><br>40.04 分 · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-5-blind-1-1-s1.mp4">MP4</a>
</td>
<td width="40%"><strong>相同五轮训练预算</strong><br>两份规则都由 DeepSeek 执行。在同一个 1-1 起点 s1，Neon 规则比 Astra 规则推进更远。</td>
</tr>
<tr>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-10-blind-1-1-s1.mp4"><img src="../../docs/media/world-1-1/learning-gpt-6.2-astra-freeze-10-1-1-s1.gif" width="100%" alt="Astra ckpt-r10 · 1-1 · 98.50"></a><br>
<strong>Astra ckpt-r10 · 1-1</strong><br>98.50 分 · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-10-blind-1-1-s1.mp4">MP4</a>
</td>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-10-blind-1-2-s1.mp4"><img src="../../docs/media/world-1-1/learning-gpt-6.2-astra-freeze-10-1-2-s1.gif" width="100%" alt="Astra ckpt-r10 · 1-2 · 19.76"></a><br>
<strong>Astra ckpt-r10 · 1-2</strong><br>19.76 分 · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-10-blind-1-2-s1.mp4">MP4</a>
</td>
<td width="40%"><strong>同一冻结版本，换关卡</strong><br>十轮训练后，DeepSeek 在 1-1 的 s1 夺旗，在 1-2 的 s1 止于 X=853。两关预热时机不同。</td>
</tr>
</tbody>
</table>

**全部 120 局的 GIF**　[裸跑 45 局](replays/bare.md) · [基础 Harness 45 局](replays/basic.md) · [学习与冻结复测 30 局](replays/learning.md)

DeepSeek 在训练第 5 轮使用 Astra 的 v4 规则首次夺旗（98.50 分）。冻结 v4 后，三个复测起点均停在 X=1825。Astra 在第 7 轮修订出 v5，此后第 8 至 10 轮沿用该版本，DeepSeek 三局均夺旗。第 10 轮结束后冻结 v5，DeepSeek 又在三个复测起点全部通关。

<details>
<summary>逐轮训练得分与冻结复测</summary>

![DeepSeek 使用 Astra 规则在训练第 5 轮得 98.50，同关复测均分 40.04，第 10 轮版本复测均分 98.50。](../../docs/media/smb1-world-1-1/training-zh.svg)

</details>

逐局索引共 120 局：45 局裸跑、45 局基础 Harness、15 局学习和 15 局冻结后评测。评测汇总记载，前两组共 90 局均留存操作日志与 30 fps 录像，录像通过了 ffprobe 检查。公开的 8 段代表录像选自全部 120 局，包括 1 局裸跑、2 局基础 Harness 和 5 局学习或复测。CSV 列出每局得分、最远 X 和原始录像的 SHA-256。[逐局成绩 CSV](runs.csv)

[CSV 字段说明（英文）](FIELDS.md) · [8 段录像的校验值](recordings.sha256)
