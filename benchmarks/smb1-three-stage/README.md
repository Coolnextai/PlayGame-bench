# 马力欧三关 · 冻结复测

[English](README.en.md) · [如何读懂成绩](READING.md) · [项目首页](../../README.md)

九个模型先各自操作马力欧，再为同样三关编写控制规则。每关训练六局后冻结规则，由同一个执行器 Gemini 4 Hydrogen 在三个起跑时机复测。 本批 324 局，包括基础 81 局、训练 162 局、冻结复测 81 局。复测通关 0 局。

<a id="results"></a>

## 冻结成绩与阶段变化

![马力欧三关冻结复测排名柱状图](ranking-zh.svg)

| 模型 | 基础 H | 冻结 H | ΔH | 原展示分 | 名次区间¹ |
| --- | ---: | ---: | ---: | ---: | ---: |
| MiniMax M4 | 6.35 | 18.62 | +12.27 | 58.81 | 1–2 |
| Qwen4 Max | 12.28 | 16.58 | +4.29 | 52.35 | 1–5 |
| Gemini 4 Carbon | 6.27 | 15.01 | +8.75 | 47.41 | 2–5 |
| Step 5 | 9.83 | 14.95 | +5.12 | 47.20 | 2–5 |
| GLM 5.4 | 8.35 | 14.89 | +6.54 | 47.02 | 3–5 |
| DeepSeek Flash | 11.06 | 13.03 | +1.97 | 41.13 | 6–7 |
| Kimi K3.1 Pro | 9.09 | 12.94 | +3.85 | 40.86 | 5–8 |
| GPT-6.2 Astra | 14.57 | 12.01 | -2.56 | 37.92 | 7–8 |
| Claude Opus 5.5 | 11.09 | 6.28 | -4.81 | 19.82 | 9–9 |

按冻结后三关均分的调和平均 H 排序。ΔH = 冻结 H − 基础 H。两阶段的关卡和起跑预热相同，执行器发生了变化，所以差值包含执行器与规则的共同影响。 Δ 用未舍入的数值计算。原发布分使用采集结束后选定的展示刻度，保留供对照。

| 模型 | 1-1 均分 | 2-1 均分 | 1-4 均分 | 基础展示分 | 展示分 Δ |
| --- | ---: | ---: | ---: | ---: | ---: |
| MiniMax M4 | 18.74 | 21.63 | 16.26 | 20.05 | +38.76 |
| Qwen4 Max | 30.32 | 11.66 | 16.07 | 38.79 | +13.56 |
| Gemini 4 Carbon | 21.66 | 10.80 | 16.39 | 19.79 | +27.63 |
| Step 5 | 23.31 | 10.45 | 16.10 | 31.05 | +16.15 |
| GLM 5.4 | 12.89 | 10.88 | 31.24 | 26.37 | +20.65 |
| DeepSeek Flash | 18.57 | 9.79 | 13.46 | 34.92 | +6.21 |
| Kimi K3.1 Pro | 17.64 | 9.75 | 13.78 | 28.71 | +12.15 |
| GPT-6.2 Astra | 21.26 | 9.21 | 10.61 | 46.00 | -8.08 |
| Claude Opus 5.5 | 3.56 | 7.35 | 16.32 | 35.01 | -15.19 |

关卡列为冻结复测的原始单局分均值。末两列沿用原发布刻度。

<a id="limitations"></a>

### 怎样读名次区间

¹ 90% 名次区间只反映固定规则下三次起跑的波动。每个模型每关只训练过一次。Carbon、Step 和 GLM 的冻结 H 相差约 0.12 分，三者在本批成绩相近。 逐模型、逐关从三局复测中有放回抽三局，重算 H 和名次，共 5,000 次（随机种子 42）。报告名次第 5、95 百分位，同分取相同名次。该方法未覆盖重新训练的波动，区间重叠也不足以证明模型等效。

<a id="gallery"></a>

## 九个模型的中位配对

每个模型有九组配对（三关 × 三种开局时机）。分别按单局分差 Δ = 冻结分 − 基础分从小到大排序，取第五组。分差相同时按关卡 1-1、2-1、1-4，再按 s1、s2、s3 排序。这里的 Δ 以单局分计，榜单中的 ΔH 以三关调和平均计。

每一行的两局都来自同一关卡、同一开局时机（括号内为预热帧数）。左边由被测模型操作，右边由 Hydrogen 执行冻结规则，分差同时包含执行器与规则的影响。动图从开局到录像末帧等距抽取 32 帧，方便比较路线。图下列出终局回执的评测分、最远横坐标和推进比例。

| 案例 | 基础评测 · 模型自己操作 | 冻结复测 · Hydrogen 操作 |
| --- | --- | --- |
| **MiniMax M4**<br>2-1 · s3（47 帧）<br>Δ +9.08 | ![MiniMax M4 2-1 s3 基础](media/minimax-2-1-s3-baseline.gif)<br>**9.86** · x=484 (14.1%) | ![MiniMax M4 2-1 s3 冻结](media/minimax-2-1-s3-frozen.gif)<br>**18.94** · x=893 (27.1%) |
| **Qwen4 Max**<br>1-4 · s1（11 帧）<br>Δ +2.48 | ![Qwen4 Max 1-4 s1 基础](media/qwen4-max-1-4-s1-baseline.gif)<br>**13.59** · x=468 (19.4%) | ![Qwen4 Max 1-4 s1 冻结](media/qwen4-max-1-4-s1-frozen.gif)<br>**16.07** · x=546 (23.0%) |
| **Gemini 4 Carbon**<br>1-4 · s2（29 帧）<br>Δ +4.77 | ![Gemini 4 Carbon 1-4 s2 基础](media/gemini-4-carbon-1-4-s2-baseline.gif)<br>**11.62** · x=406 (16.6%) | ![Gemini 4 Carbon 1-4 s2 冻结](media/gemini-4-carbon-1-4-s2-frozen.gif)<br>**16.39** · x=556 (23.4%) |
| **Step 5**<br>1-1 · s2（29 帧）<br>Δ +3.48 | ![Step 5 1-1 s2 基础](media/step-5-1-1-s2-baseline.gif)<br>**15.61** · x=736 (22.3%) | ![Step 5 1-1 s2 冻结](media/step-5-1-1-s2-frozen.gif)<br>**19.09** · x=891 (27.3%) |
| **GLM 5.4**<br>1-1 · s1（11 帧）<br>Δ +8.68 | ![GLM 5.4 1-1 s1 基础](media/glm-5.4-1-1-s1-baseline.gif)<br>**3.77** · x=208 (5.4%) | ![GLM 5.4 1-1 s1 冻结](media/glm-5.4-1-1-s1-frozen.gif)<br>**12.45** · x=595 (17.8%) |
| **DeepSeek Flash**<br>1-4 · s3（47 帧）<br>Δ +0.57 | ![DeepSeek Flash 1-4 s3 基础](media/deepseek-flash-1-4-s3-baseline.gif)<br>**13.09** · x=452 (18.7%) | ![DeepSeek Flash 1-4 s3 冻结](media/deepseek-flash-1-4-s3-frozen.gif)<br>**13.66** · x=470 (19.5%) |
| **Kimi K3.1 Pro**<br>2-1 · s1（11 帧）<br>Δ +4.31 | ![Kimi K3.1 Pro 2-1 s1 基础](media/kimi-k3.1-pro-2-1-s1-baseline.gif)<br>**5.15** · x=272 (7.4%) | ![Kimi K3.1 Pro 2-1 s1 冻结](media/kimi-k3.1-pro-2-1-s1-frozen.gif)<br>**9.46** · x=466 (13.5%) |
| **GPT-6.2 Astra**<br>2-1 · s3（47 帧）<br>Δ -2.49 | ![GPT-6.2 Astra 2-1 s3 基础](media/gpt-6.2-astra-2-1-s3-baseline.gif)<br>**10.88** · x=530 (15.5%) | ![GPT-6.2 Astra 2-1 s3 冻结](media/gpt-6.2-astra-2-1-s3-frozen.gif)<br>**8.39** · x=418 (12.0%) |
| **Claude Opus 5.5**<br>2-1 · s1（11 帧）<br>Δ +0.71 | ![Claude Opus 5.5 2-1 s1 基础](media/claude-opus-5-5-2-1-s1-baseline.gif)<br>**6.64** · x=339 (9.5%) | ![Claude Opus 5.5 2-1 s1 冻结](media/claude-opus-5-5-2-1-s1-frozen.gif)<br>**7.35** · x=371 (10.5%) |

查看完整录像：解压发布包，打开 index.html，按表中的模型、关卡、局次切换基础或冻结阶段。 [发布包](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-05)

<a id="replays"></a>

## 补跑记录

18 局带补跑标记，其中训练 10 局、冻结复测 8 局。17 局属于启动回退：原分均为 0，最远位置仍在起点 x=40。发布的补跑脚本还要求原操作日志含 boot-fallback 标记。公开包保留了这些原局的检查点摘要和替代局路径，未逐局收录原操作日志。余下 1 局是 Carbon 的 1-1 s2：一次动作被拒后连续六次执行器请求报错，原始日志和录像在 superseded/carbon-1-1-s2/。

发布包的 scores.json 可按局次查询来源目录。启动回退的判据见 code/experiments/smb1_v3_fixcheck/replay_interrupted_episodes.py，Qwen 的补跑使用同目录下的 complete_astra_qwen.py。

| 模型 | 关卡 | 阶段 | 局次 | 原分 | 原因 | 规则 | 预热帧 | 纳入分 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.5 | 1-1 | 训练 | r06-1-1 | 0.00 | 启动回退 | v8 | 40 | 3.43 |
| Claude Opus 5.5 | 1-1 | 冻结 | eval_1-1_s1 | 0.00 | 启动回退 | v2 | 11 | 3.36 |
| Claude Opus 5.5 | 1-1 | 冻结 | eval_1-1_s2 | 0.00 | 启动回退 | v2 | 29 | 3.97 |
| Claude Opus 5.5 | 1-1 | 冻结 | eval_1-1_s3 | 0.00 | 启动回退 | v2 | 47 | 3.36 |
| Claude Opus 5.5 | 2-1 | 训练 | r02-2-1 | 0.00 | 启动回退 | v1 | 8 | 6.99 |
| Claude Opus 5.5 | 1-4 | 训练 | r03-1-4 | 0.00 | 启动回退 | v1 | 16 | 16.39 |
| Claude Opus 5.5 | 1-4 | 训练 | r05-1-4 | 0.00 | 启动回退 | v3 | 32 | 13.21 |
| Gemini 4 Carbon | 1-1 | 冻结 | eval_1-1_s2 | 3.59 | 连续请求报错 | v1 | 29 | 32.07 |
| Gemini 4 Carbon | 1-1 | 冻结 | eval_1-1_s3 | 0.00 | 启动回退 | v1 | 47 | 15.32 |
| Gemini 4 Carbon | 2-1 | 训练 | r04-2-1 | 0.00 | 启动回退 | v1 | 24 | 10.88 |
| Gemini 4 Carbon | 2-1 | 训练 | r05-2-1 | 0.00 | 启动回退 | v1 | 32 | 10.21 |
| Gemini 4 Carbon | 1-4 | 训练 | r01-1-4 | 0.00 | 启动回退 | v0 | 0 | 12.89 |
| Gemini 4 Carbon | 1-4 | 训练 | r02-1-4 | 0.00 | 启动回退 | v0 | 8 | 13.53 |
| MiniMax M4 | 1-4 | 训练 | r04-1-4 | 0.00 | 启动回退 | v2 | 24 | 16.26 |
| MiniMax M4 | 1-4 | 冻结 | eval_1-4_s2 | 0.00 | 启动回退 | v4 | 29 | 16.26 |
| Qwen4 Max | 2-1 | 训练 | r06-2-1 | 0.00 | 启动回退 | v5 | 40 | 8.81 |
| Qwen4 Max | 2-1 | 冻结 | eval_2-1_s1 | 0.00 | 启动回退 | v3 | 11 | 10.88 |
| Qwen4 Max | 2-1 | 冻结 | eval_2-1_s2 | 0.00 | 启动回退 | v3 | 29 | 11.32 |

Kimi 的 2-1 和 1-4 在部分训练复盘耗尽重试后冻结 v0。这两关的复测均使用该版本，CSV 中没有 Kimi 的补跑标记。

[逐局原始证据路径](replays.csv) · [字段与关联键](FIELDS.md)

## 离线复核

在仓库根目录运行

~~~sh
make verify
make charts
python3 benchmarks/smb1-three-stage/score.py --ci
~~~

解压发布包后打开 index.html 可按模型、关卡与阶段观看有效录像。 [发布包](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-05) · [规范](SPEC.md) · [逐局 CSV](runs.csv)
