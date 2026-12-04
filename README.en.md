<div align="center">

# RSIGames-PlayBench — Can AI get better at playing games on its own?

[![Models: 15](https://img.shields.io/badge/Models-15-38678a)](benchmarks/world-1-1/README.en.md#results) [![Runs: 120](https://img.shields.io/badge/Runs-120-467560)](benchmarks/world-1-1/runs.csv) [![Code: Apache-2.0](https://img.shields.io/badge/Code-Apache--2.0-38678a)](LICENSE) [![Docs and data: CC BY 4.0](https://img.shields.io/badge/Docs_%26_data-CC_BY_4.0-776b55)](LICENSE)

**English** · [简体中文](README.md)

</div>

[![World 1-1 panorama stitched from the Hydrogen basic Harness run on seed s1. Open the full replay.](docs/media/mario/world-1-1-panorama.png)](https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/hydrogen-basic-1-1-s1.mp4)

PlayBench tests recursive self-improvement (RSI) in games. An AI agent plays in real time, reviews its failures and rewrites its own control rules. We then freeze those rules and test them from new starting points. The first game is *Super Mario Bros.*

PlayBench evaluates real-time control by AI agents in World 1-1 of Super Mario Bros. on the NES. The main leaderboard compares models using the same single-episode control loop (the basic Harness) and the same starting timings. It measures how far each model gets and whether it reaches the flag.

## World 1-1 leaderboard

At 45 Hz with one life per run, 15 models each played three fixed starting timings. None of the 45 runs reached the flag. Only gemini-4-hydrogen averaged more than a quarter of the level (26.66%). The other 14 averaged less than 25%. Mean scores ranged from **10.10 to 18.66**.

![Scores at three starting timings per model. Diamonds show means and the dashed line marks the bare baseline.](docs/media/mario/basic-harness-en.svg)

[Results by progress band](benchmarks/world-1-1/README.en.md#results) · [Per-run data](benchmarks/world-1-1/runs.csv) · [Historical conformance](benchmarks/world-1-1/conformance-2026-12-03.md)

## Diagnostic tracks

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

## Offline verification

From the repository root, run the scorer with the Python 3 standard library. No ROM or model credentials are required.

```sh
python3 benchmarks/world-1-1/score.py
```

Position suffices to reconstruct 111 unfinished scores. The nine clear scores are consistent with their finish ticks and permitted bonuses. Independent verification of the status bonus requires damage and final-power records. Re-running model calls also requires the original runner, pinned basic Harness and full prompts. [Field definitions](benchmarks/world-1-1/FIELDS.md) · [Submission and review (中文)](CONTRIBUTING.md)

[Methodology (中文)](docs/methodology.md) · [Terms and versions](docs/glossary.md) · [Historical benchmarks](archive/README.md) · [Upstream framework](https://github.com/Coolnextai/RSIGames-Play) · [Upstream code license](benchmarks/LICENSE)

Project-owned code uses Apache-2.0. Original documentation and data use CC BY 4.0. Game footage in GIFs and MP4s belongs to its respective rights holders and is presented for evaluation and review. The repository distributes no ROMs. [License and attribution](LICENSE) · [Roadmap](ROADMAP.md)
