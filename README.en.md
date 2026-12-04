# RSIGames-PlayBench

**English** · [简体中文](README.md)

What can a model do in Super Mario Bros.? How does its performance change when it can retry a task or learn from earlier runs? PlayBench offers two experiments with run records, recordings and offline scorers.

In **bare** play, the model chooses actions directly. The short-task **Harness** adds visual subgoals, stall checks and reflection after failure. The full-level **basic Harness** returns control at the first hazard and allows stationary defense while the model is thinking. **Frozen rules** are learned during training and held fixed during retests. [Terms and versions](docs/glossary.md)

## Short tasks (smb1-v2)

Fifteen models each attempted 20 public tasks covering jumping, hazard avoidance, instruction following, multi-step planning and recovery.

- On a single bare attempt, `gpt-6.2-astra` and `gemini-4-neon` tied at 13/20 passes.
- The top five also received up to three attempts per task. Compared with independent retries, the Harness gave `gpt-6.2-astra` five more passes and `gpt-6.2-sol` four fewer.

![Top-five pass counts for a single bare attempt, independent retries and the Harness](docs/media/smb1-v2/top5-en.svg)

[Results and methods](benchmarks/short-tasks/README.en.md) · [Recording gallery (Chinese captions)](benchmarks/short-tasks/gallery.md) · [Frame records for all 531 attempts](benchmarks/short-tasks/results/2026-12-02/attempts.jsonl.gz)

## World 1-1

The game runs at 45 Hz with one life per episode. Every model plays at the same three starting timings.

- All 45 bare runs ended at the first Goomba with 6.17 points.
- With the basic Harness, model means ranged from 10.10 to 18.66. `gemini-4-hydrogen` scored highest. No model cleared the level.
- `deepseek-v4.1-flash-1017` cleared 0/3 with the basic Harness. With frozen v5 rules from `gpt-6.2-astra`, the same player cleared 3/3 on the same world, averaging 98.50.

> The rule-learning condition received ten extra training runs. Isolating the effect of rule extraction requires an equal-practice control with extraction disabled. World 1-2 also lacks a basic-Harness control at the matched starting timings. [Limitations](benchmarks/world-1-1/README.en.md#limitations)

![Basic Harness means for 15 models against the bare baseline](docs/media/mario/basic-harness-en.svg)

[Results and methods](benchmarks/world-1-1/README.en.md) · [Three-tier protocol (中文)](docs/realtime-protocol-v2.md) · [Mario rules (中文)](benchmarks/world-1-1/protocol.md) · [120 runs (CSV)](benchmarks/world-1-1/runs.csv)

## Offline verification

Run these commands from the repository root with Make and the Python 3 standard library. No model credentials or ROM are required. Each benchmark page also provides its standalone Python command.

```sh
make verify
make test
```

The short-task scorer reads frame events. For World 1-1 and its transfer tests, the scorer reconstructs 111 unfinished scores from position and checks nine clear scores against finish ticks and permitted status bonuses.

[Methodology (中文)](docs/methodology.md) · [Contributing (中文)](CONTRIBUTING.md) · [Archived v1 proposal (中文)](archive/smb1-v1/README.md) · [Upstream framework and data revision](https://github.com/Coolnextai/RSIGames-Play/tree/3481dcf1bb54b0976da094a037a2a79cea8b2db5) · [Upstream code license](benchmarks/LICENSE)
