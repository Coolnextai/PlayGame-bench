<div align="center">

# RSIGames-PlayBench

**A real-time benchmark for Super Mario Bros. World 1-1**

**English** · [简体中文](README.md)

[Specification](benchmarks/world-1-1/SPEC.en.md) · [Leaderboard](benchmarks/world-1-1/README.en.md#results) · [Replays](benchmarks/world-1-1/README.en.md#media) · [Verify scores](#verify)

</div>

<p align="center">
  <a href="benchmarks/world-1-1/README.en.md#media"><img src="docs/media/world-1-1/world-1-1-s1-comparison.gif" width="100%" alt="Gameplay from seed s1: bare 6.17, basic Harness 15.34, frozen rules 98.50"></a>
</p>

**One start, three control setups.** Left and center show Astra playing bare and with the basic Harness. Right shows DeepSeek using Astra rules frozen after ten training rounds. The scores are for individual 1-1 runs on seed s1. Excerpts start at different times.

PlayBench evaluates real-time control by AI agents in World 1-1 of Super Mario Bros. on the NES. The main leaderboard compares models using the same single-episode control loop (the basic Harness) and the same starting timings. It measures how far each model gets and whether it reaches the flag.

### Explore the 120 runs

| Bare | Basic Harness · leaderboard | Training and frozen retests |
| --- | --- | --- |
| [45 GIFs](benchmarks/world-1-1/replays/bare.md) · direct actions | [45 GIFs](benchmarks/world-1-1/replays/basic.md) · single-episode control | [30 GIFs](benchmarks/world-1-1/replays/learning.md) · training and held-out starts |

## World 1-1 leaderboard

The game runs continuously at 45 Hz. Each agent has one life to reach the flag at X=3161 from X=40. Models are ranked by mean score over three fixed starting timings. Individual scores and clear counts are reported alongside the mean.

Across 15 models, basic Harness means ranged from **10.10 to 18.66**. `gemini-4-hydrogen` had the highest mean. None of the 45 runs cleared the level. Only 0.04 points separated third and fifth place, too little evidence to distinguish those models on three runs each.

![Three individual scores and the basic Harness mean for each model, against the bare baseline](docs/media/mario/basic-harness-en.svg)

[Full results](benchmarks/world-1-1/README.en.md#results) · [120 run records](benchmarks/world-1-1/runs.csv) · [Replays](benchmarks/world-1-1/README.en.md#media)

## Diagnostic tracks

In bare play the model chooses actions directly. All 45 bare runs ended at the first Goomba. The learning track fixes the in-game player and retests frozen rules from different training budgets. Isolating the effect of rule extraction requires an equal-practice control with extraction disabled. Transfer to World 1-2 still needs a basic Harness baseline at matching start timings. [Frozen-rule retests](benchmarks/world-1-1/README.en.md#frozen-retests) · [Limitations](benchmarks/world-1-1/README.en.md#limitations)

<a id="verify"></a>

## Offline verification

From the repository root, run the scorer with the Python 3 standard library. No ROM or model credentials are required.

```sh
python3 benchmarks/world-1-1/score.py
```

Position suffices to reconstruct 111 unfinished scores. The nine clear scores are consistent with their finish ticks and permitted bonuses. Independent verification of the status bonus requires damage and final-power records. Re-running model calls also requires the original runner, pinned basic Harness and full prompts. [Field definitions](benchmarks/world-1-1/FIELDS.md) · [Submission and review (中文)](CONTRIBUTING.md)

[Methodology (中文)](docs/methodology.md) · [Terms and versions](docs/glossary.md) · [Historical benchmarks](archive/README.md) · [Upstream framework](https://github.com/Coolnextai/RSIGames-Play) · [Upstream code license](benchmarks/LICENSE)
