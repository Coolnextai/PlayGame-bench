<div align="center">

# RSIGames-PlayBench：AI 能不能自己把游戏越玩越好？

[![Models: 9](https://img.shields.io/badge/Models-9-38678a)](benchmarks/smb1-v3/README.md) [![Frozen retests: 81](https://img.shields.io/badge/Frozen_retests-81-467560)](benchmarks/smb1-v3/runs.csv) [![Code: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-38678a)](LICENSE) [![Docs and data: CC BY 4.0](https://img.shields.io/badge/Docs_%26_data-CC_BY_4.0-776b55)](LICENSES/CC-BY-4.0.txt)

[English](README.en.md) · **简体中文**

</div>

## 马力欧 v3 · 三关冻结复测

九个模型先各自操作马力欧，再为同样三关编写控制规则。每关训练六局后冻结规则，由同一个执行器 Gemini 4 Hydrogen 在三个起跑时机复测。

![马力欧 v3 冻结复测排名柱状图](benchmarks/smb1-v3/ranking-zh.svg)

| 模型 | 基础 H | 冻结 H | ΔH |
| --- | ---: | ---: | ---: |
| MiniMax M4 | 6.35 | 18.62 | +12.27 |
| Qwen4 Max | 12.28 | 16.58 | +4.29 |
| Gemini 4 Carbon | 6.27 | 15.01 | +8.75 |
| Step 5 | 9.83 | 14.95 | +5.12 |
| GLM 5.4 | 8.35 | 14.89 | +6.54 |
| DeepSeek Flash | 11.06 | 13.03 | +1.97 |
| Kimi K3.1 Pro | 9.09 | 12.94 | +3.85 |
| GPT-6.2 Astra | 14.57 | 12.01 | -2.56 |
| Claude Opus 5.5 | 11.09 | 6.28 | -4.81 |

按冻结后三关均分的调和平均 H 排序。ΔH = 冻结 H − 基础 H。两阶段的关卡和起跑预热相同，执行器发生了变化，所以差值包含执行器与规则的共同影响。

[逐关成绩与补跑记录](benchmarks/smb1-v3/README.md) · [评测规范](benchmarks/smb1-v3/SPEC.md) · [逐局数据](benchmarks/smb1-v3/runs.csv)

### 同一起点的三组录像

每一行的两局都来自同一关卡、同一开局时机（括号内为预热帧数）。左边由被测模型操作，右边由 Hydrogen 执行冻结规则，分差同时包含执行器与规则的影响。动图从开局到录像末帧等距抽取 32 帧，方便比较路线。图下列出终局回执的评测分、最远横坐标和推进比例。

| 案例 | 基础评测 · 模型自己操作 | 冻结复测 · Hydrogen 操作 |
| --- | --- | --- |
| **分数上升 · MiniMax M4**<br>2-1 · s1（11 帧）<br>Δ +26.40 | ![MiniMax M4 2-1 s1 基础](benchmarks/smb1-v3/media/minimax-2-1-s1-baseline.gif)<br>**6.64** · x=339 (9.5%) | ![MiniMax M4 2-1 s1 冻结](benchmarks/smb1-v3/media/minimax-2-1-s1-frozen.gif)<br>**33.04** · x=1528 (47.2%) |
| **分数接近 · DeepSeek Flash**<br>1-4 · s3（47 帧）<br>Δ +0.57 | ![DeepSeek Flash 1-4 s3 基础](benchmarks/smb1-v3/media/deepseek-flash-1-4-s3-baseline.gif)<br>**13.09** · x=452 (18.7%) | ![DeepSeek Flash 1-4 s3 冻结](benchmarks/smb1-v3/media/deepseek-flash-1-4-s3-frozen.gif)<br>**13.66** · x=470 (19.5%) |
| **分数下降 · GPT-6.2 Astra**<br>1-1 · s1（11 帧）<br>Δ -22.93 | ![GPT-6.2 Astra 1-1 s1 基础](benchmarks/smb1-v3/media/gpt-6.2-astra-1-1-s1-baseline.gif)<br>**41.61** · x=1895 (59.4%) | ![GPT-6.2 Astra 1-1 s1 冻结](benchmarks/smb1-v3/media/gpt-6.2-astra-1-1-s1-frozen.gif)<br>**18.68** · x=873 (26.7%) |

这三组按单局分差选例。MiniMax 的 +26.40 是它九组配对中的最大增幅，中位数为 +9.08。DeepSeek 此例接近持平，Astra 此例下降。 [查看九个模型各自的中位配对](benchmarks/smb1-v3/README.md#gallery)

<a id="verify"></a>

### 离线复核

~~~sh
make verify
make charts
python3 benchmarks/smb1-v3/score.py --ci
~~~

在仓库根目录运行，只需 Python 3 标准库和 make。 [324 局录像与源码](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-05) · [历史 World 1-1](benchmarks/world-1-1/README.md) · [更早的评测](archive/README.md)

自有代码采用 Apache-2.0，原创文档与数据采用 CC BY 4.0。游戏画面权利归原权利人。仓库不分发 ROM。 [许可与署名](LICENSE) · [上游框架](https://github.com/Coolnextai/RSIGames-Play) · [后续计划](ROADMAP.md)
