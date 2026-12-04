# RSIGames-PlayBench

**English** · [简体中文](README.md)

Two Super Mario Bros. benchmarks compare 15 models and measure how the same model plays with different harness configurations.

| Benchmark | Model comparison | Harness comparison |
| --- | --- | --- |
| [20 short tasks](benchmarks/smb1/README.md#结果) | Astra and Neon tied for the most single-attempt passes at 13/20. | With up to three attempts per task, Astra passed five more tasks using the harness than with independent retries. Sol passed four fewer. The archive contains 531 attempts. |
| [World 1-1](benchmarks/smb1-world-1-1/results.en.md) | Each model played at three matched start timings. All scored 6.17 without the harness. Hydrogen led with the basic harness at 18.66. None cleared the level in either condition. | DeepSeek cleared 0/3 with the basic harness and 3/3 with frozen Astra v5 rules, averaging 98.50 after ten additional training runs. A matched cross-world baseline is still missing. |

![Tasks passed by five models given one attempt, independent retries or harness-assisted retries](docs/media/smb1-v2/top5-en.svg)

[Short-task recordings](benchmarks/smb1/README.md#完整录像)

## Mario real-time full-level benchmark

[Three-tier real-time protocol (中文)](docs/realtime-protocol-v2.md) · [Mario controls, scoring and audit requirements (中文)](benchmarks/smb1-world-1-1/protocol.md) · [Source collection and evidence coverage (中文)](benchmarks/smb1-world-1-1/collection.md)

![Three-run basic-harness means for 15 models against the unaided baseline](docs/media/mario/basic-harness-en.svg)

[Leaderboard and frozen-rule retests](benchmarks/smb1-world-1-1/results.en.md) · [120 full-level runs (CSV)](benchmarks/smb1-world-1-1/runs.csv) · [Full-level results and recordings](benchmarks/smb1-world-1-1/results.en.md)

## Verify the scores

Run both commands from the repository root with Python 3. They read the archived data and require no model credentials or game ROM.

```sh
python3 benchmarks/smb1/score.py
python3 benchmarks/smb1-world-1-1/score.py
```

The short-task scorer derives passes and progress from frame events. The full-level audit reconstructs 111 unfinished scores from position and checks nine clear scores against finish ticks and permitted status bonuses. The [eight original full-level recordings](benchmarks/smb1-world-1-1/recordings/) are included here. The short-task video archive is hosted in the upstream releases.

[Evaluation protocol](docs/evaluation.md) · [Archived SMB1 v1 specification](benchmarks/smb1/archive/smb1-v1.md) · [Upstream framework and data revision](https://github.com/Coolnextai/RSIGames-Play/tree/3481dcf1bb54b0976da094a037a2a79cea8b2db5) · [Upstream code license](benchmarks/LICENSE)
