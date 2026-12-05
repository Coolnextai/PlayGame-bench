<div align="center">

# RSIGames-PlayBench — Can AI get better at playing games on its own?

[![Models: 9](https://img.shields.io/badge/Models-9-38678a)](benchmarks/smb1-v3/README.en.md) [![Blind runs: 81](https://img.shields.io/badge/Blind_runs-81-467560)](benchmarks/smb1-v3/runs.csv) [![Code: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-38678a)](LICENSE) [![Docs and data: CC BY 4.0](https://img.shields.io/badge/Docs_%26_data-CC_BY_4.0-776b55)](LICENSE)

**English** · [简体中文](README.md)

</div>

## Mario v3 · Three-level blind evaluation

Nine models learned control rules for Super Mario Bros. stages 1-1, 2-1 and 1-4. After training, the same Gemini 4 Hydrogen executor played three blind runs on each stage using each learner’s frozen rules. MiniMax M4 led with 58.81 points, followed by Qwen4 Max (52.35) and Gemini 4 Carbon (47.41).

![Nine models ranked by blind test score](benchmarks/smb1-v3/leaderboard-en.svg)

[Three-level results and scoring](benchmarks/smb1-v3/README.en.md) · [Per-run data](benchmarks/smb1-v3/runs.csv) · [Videos, scores and source (ZIP)](https://github.com/Coolnextai/RSIGames-PlayBench/releases/download/mario-v3-2026-12-05/mario-v3-2026-12-05.zip)

## Historical World 1-1 benchmark

The earlier study compared 15 models under the basic Harness on one stage. [World 1-1 leaderboard and methods](benchmarks/world-1-1/README.en.md) · [120 historical runs](benchmarks/world-1-1/runs.csv)

### Historical diagnostic tracks

DeepSeek played all three runs below on 1-1 seed s1. Clips show different moments. The bare and basic configurations differ in both control logic and actions. The third run adds Astra rules frozen after ten training episodes. Measuring the rules’ contribution requires an equal-practice control with rule extraction disabled.

| Bare · 6.17 | Basic Harness · 8.86 | Astra rules after 10 rounds · 98.50 |
| --- | --- | --- |
| ![DeepSeek · 6.17](docs/media/world-1-1/bare-deepseek-v4.1-flash-1017-s1.gif) | ![DeepSeek · 8.86](docs/media/world-1-1/basic-deepseek-v4.1-flash-1017-s1.gif) | ![DeepSeek + Astra · 98.50](docs/media/world-1-1/learning-gpt-6.2-astra-freeze-10-1-1-s1.gif) |

[Frozen-rule retests](benchmarks/world-1-1/README.en.md#frozen-retests)

### Explore the 120 runs

| Bare | Basic Harness · leaderboard | Training and frozen retests |
| --- | --- | --- |
| [45 GIFs](benchmarks/world-1-1/replays/bare.md) · direct actions | [45 GIFs](benchmarks/world-1-1/replays/basic.md) · single-episode control | [30 GIFs](benchmarks/world-1-1/replays/learning.md) · training and held-out starts |

<a id="verify"></a>

## Historical World 1-1 verification

From the repository root, run the scorer with the Python 3 standard library. No ROM or model credentials are required.

```sh
python3 benchmarks/world-1-1/score.py
```

Position suffices to reconstruct 111 unfinished scores. The nine clear scores are consistent with their finish ticks and permitted bonuses. Independent verification of the status bonus requires damage and final-power records. Re-running model calls also requires the original runner, pinned basic Harness and full prompts. [Field definitions](benchmarks/world-1-1/FIELDS.md) · [Submission and review (中文)](CONTRIBUTING.md)

[Methodology (中文)](docs/methodology.md) · [Terms and versions](docs/glossary.md) · [Historical benchmarks](archive/README.md) · [Upstream framework](https://github.com/Coolnextai/RSIGames-Play) · [Upstream code license](benchmarks/LICENSE)

Project-owned code uses Apache-2.0. Original documentation and data use CC BY 4.0. Game footage in GIFs and MP4s belongs to its respective rights holders and is presented for evaluation and review. The repository distributes no ROMs. [License and attribution](LICENSE) · [Roadmap](ROADMAP.md)
