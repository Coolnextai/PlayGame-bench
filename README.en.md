<div align="center">

# RSIGames-PlayBench — Can AI get better at playing games on its own?

[![Models: 9](https://img.shields.io/badge/Models-9-38678a)](benchmarks/smb1-v3/README.en.md) [![Frozen retests: 81](https://img.shields.io/badge/Frozen_retests-81-467560)](benchmarks/smb1-v3/runs.csv) [![Code: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-38678a)](LICENSE) [![Docs and data: CC BY 4.0](https://img.shields.io/badge/Docs_%26_data-CC_BY_4.0-776b55)](LICENSES/CC-BY-4.0.txt)

**English** · [简体中文](README.md)

</div>

## Mario v3 · Three-stage frozen retest

Nine models first played Mario themselves, then wrote control rules for the same three stages. After six training episodes per stage, Gemini 4 Hydrogen played each frozen rule set at three starting timings.

![Mario v3 frozen-retest ranking bar chart](benchmarks/smb1-v3/ranking-en.svg)

| Learner | Baseline H | Frozen H | ΔH |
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

Ranked by frozen H, the harmonic mean of the three stage means. ΔH is frozen H minus baseline H. The stages and starting timings match, but the executor changes, so the difference includes both executor and rule effects.

[Stage scores and replay ledger](benchmarks/smb1-v3/README.en.md) · [Protocol](benchmarks/smb1-v3/SPEC.en.md) · [Episode data](benchmarks/smb1-v3/runs.csv)

### Three pairs from matched starts

Each pair shares a stage and start timing (warm-up frames in parentheses). The learner plays on the left and Hydrogen uses its frozen rules on the right, so the difference includes both changes. Each preview samples 32 evenly spaced frames from the first to the last recorded frame so you can compare routes. Captions give the recorded episode score, furthest x and percentage of the stage traversed.

| Case | Baseline · learner plays | Frozen retest · Hydrogen plays |
| --- | --- | --- |
| **Increase · MiniMax M4**<br>2-1 · s1 (11 frames)<br>Δ +26.40 | ![MiniMax M4 2-1 s1 baseline](benchmarks/smb1-v3/media/minimax-2-1-s1-baseline.gif)<br>**6.64** · x=339 (9.5%) | ![MiniMax M4 2-1 s1 frozen](benchmarks/smb1-v3/media/minimax-2-1-s1-frozen.gif)<br>**33.04** · x=1528 (47.2%) |
| **Near match · DeepSeek Flash**<br>1-4 · s3 (47 frames)<br>Δ +0.57 | ![DeepSeek Flash 1-4 s3 baseline](benchmarks/smb1-v3/media/deepseek-flash-1-4-s3-baseline.gif)<br>**13.09** · x=452 (18.7%) | ![DeepSeek Flash 1-4 s3 frozen](benchmarks/smb1-v3/media/deepseek-flash-1-4-s3-frozen.gif)<br>**13.66** · x=470 (19.5%) |
| **Decrease · GPT-6.2 Astra**<br>1-1 · s1 (11 frames)<br>Δ -22.93 | ![GPT-6.2 Astra 1-1 s1 baseline](benchmarks/smb1-v3/media/gpt-6.2-astra-1-1-s1-baseline.gif)<br>**41.61** · x=1895 (59.4%) | ![GPT-6.2 Astra 1-1 s1 frozen](benchmarks/smb1-v3/media/gpt-6.2-astra-1-1-s1-frozen.gif)<br>**18.68** · x=873 (26.7%) |

These examples illustrate different episode-score changes. MiniMax’s +26.40 is its largest gain across nine pairs, with a median of +9.08. The DeepSeek pair changes little and the Astra pair declines. [See the median pair for each of the nine learners](benchmarks/smb1-v3/README.en.md#gallery)

<a id="verify"></a>

### Offline verification

~~~sh
make verify
make charts
python3 benchmarks/smb1-v3/score.py --ci
~~~

Run from the repository root with make and the Python 3 standard library. [324 recordings and source](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-05) · [Historical World 1-1](benchmarks/world-1-1/README.en.md) · [Earlier benchmarks](archive/README.md)

Project code uses Apache-2.0 and original documents and data use CC BY 4.0. Game footage belongs to its rights holders. No ROM is distributed. [Attribution](LICENSE) · [Upstream framework](https://github.com/Coolnextai/RSIGames-Play) · [Roadmap](ROADMAP.md)
