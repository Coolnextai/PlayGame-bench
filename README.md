<div align="center">

# RSIGames-PlayBench：AI 能不能自己把游戏越玩越好？

[![Models: 9](https://img.shields.io/badge/Models-9-38678a)](benchmarks/smb1-v3/README.md) [![Frozen retests: 81](https://img.shields.io/badge/Frozen_retests-81-467560)](benchmarks/smb1-v3/runs.csv) [![Code: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-38678a)](LICENSE) [![Docs and data: CC BY 4.0](https://img.shields.io/badge/Docs_%26_data-CC_BY_4.0-776b55)](LICENSES/CC-BY-4.0.txt)

[English](README.en.md) · **简体中文**

</div>

## 马力欧 v3 · 三关冻结复测

九个模型先各自操作马力欧，再为同样三关编写控制规则。每关训练六局后冻结规则，由同一个执行器 Gemini 4 Hydrogen 在三个起跑时机复测。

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

按冻结后三关均分的调和平均 H 排序。ΔH = 冻结 H − 基础 H。两阶段的关卡和起跑预热相同，执行器发生了变化，所以差值包含执行器与规则的共同影响。

¹ 90% 名次区间只反映固定规则下三次起跑的波动。每个模型每关只训练过一次。Carbon、Step 和 GLM 的冻结 H 相差约 0.12 分，三者在本批成绩相近。

[逐关成绩与补跑记录](benchmarks/smb1-v3/README.md) · [评测规范](benchmarks/smb1-v3/SPEC.md) · [逐局数据](benchmarks/smb1-v3/runs.csv)

### 同一起跑时机的两局录像

MiniMax M4，2-1，s1，预热 11 帧。下图各取录像末段，完整录像可在发布包的 index.html 中按阶段查看。

| 基础评测 · MiniMax 操作 · 6.64 分 | 冻结复测 · Hydrogen 操作 · 33.04 分 |
| --- | --- |
| ![MiniMax 2-1 s1 baseline](benchmarks/smb1-v3/media/minimax-2-1-s1-baseline.gif) | ![MiniMax 2-1 s1 frozen](benchmarks/smb1-v3/media/minimax-2-1-s1-frozen.gif) |

<a id="verify"></a>

### 离线复核

~~~sh
make verify
python3 benchmarks/smb1-v3/score.py --ci
~~~

在仓库根目录运行，只需 Python 3 标准库和 make。 [324 局录像与源码](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-05) · [历史 World 1-1](benchmarks/world-1-1/README.md) · [更早的评测](archive/README.md)

自有代码采用 Apache-2.0，原创文档与数据采用 CC BY 4.0。游戏画面权利归原权利人。仓库不分发 ROM。 [许可与署名](LICENSE) · [上游框架](https://github.com/Coolnextai/RSIGames-Play) · [后续计划](ROADMAP.md)
