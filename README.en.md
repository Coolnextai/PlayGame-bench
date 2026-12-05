<div align="center">

# RSIGames-PlayBench — Can AI get better at playing games on its own?

[![Models: 9](https://img.shields.io/badge/Models-9-38678a)](benchmarks/smb1-v3/README.en.md) [![Frozen retests: 81](https://img.shields.io/badge/Frozen_retests-81-467560)](benchmarks/smb1-v3/runs.csv) [![Code: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-38678a)](LICENSE) [![Docs and data: CC BY 4.0](https://img.shields.io/badge/Docs_%26_data-CC_BY_4.0-776b55)](LICENSES/CC-BY-4.0.txt)

**English** · [简体中文](README.md)

</div>

## Mario v3 · Three-stage frozen retest

Nine models first played Mario themselves, then wrote control rules for the same three stages. After six training episodes per stage, Gemini 4 Hydrogen played each frozen rule set at three starting timings.

| Learner | Baseline H | Frozen H | ΔH | Release score | Rank interval¹ |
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

Ranked by frozen H, the harmonic mean of the three stage means. ΔH is frozen H minus baseline H. The stages and starting timings match, but the executor changes, so the difference includes both executor and rule effects.

¹ The 90% rank intervals reflect variation across starts for fixed rules. Each learner trained once per stage. Carbon, Step and GLM span about 0.12 frozen H points and form a close group in this batch.

[Stage scores and replay ledger](benchmarks/smb1-v3/README.en.md) · [Protocol](benchmarks/smb1-v3/SPEC.en.md) · [Episode data](benchmarks/smb1-v3/runs.csv)

### Two runs from the same start

MiniMax M4 on 2-1, s1, with 11 warm-up frames. The clips show the closing seconds of each recording. Open index.html in the release to inspect both full runs by phase.

| Baseline · MiniMax plays · 6.64 | Frozen retest · Hydrogen plays · 33.04 |
| --- | --- |
| ![MiniMax 2-1 s1 baseline](benchmarks/smb1-v3/media/minimax-2-1-s1-baseline.gif) | ![MiniMax 2-1 s1 frozen](benchmarks/smb1-v3/media/minimax-2-1-s1-frozen.gif) |

<a id="verify"></a>

### Offline verification

~~~sh
make verify
python3 benchmarks/smb1-v3/score.py --ci
~~~

Run from the repository root with make and the Python 3 standard library. [324 recordings and source](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-05) · [Historical World 1-1](benchmarks/world-1-1/README.en.md) · [Earlier benchmarks](archive/README.md)

Project code uses Apache-2.0 and original documents and data use CC BY 4.0. Game footage belongs to its rights holders. No ROM is distributed. [Attribution](LICENSE) · [Upstream framework](https://github.com/Coolnextai/RSIGames-Play) · [Roadmap](ROADMAP.md)
