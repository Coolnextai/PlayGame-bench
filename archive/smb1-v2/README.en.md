# Short tasks (smb1-v2)

**English** · [简体中文](README.md)

**Archived.** This dataset is closed to updates. [Current three-stage Mario benchmark](../../benchmarks/smb1-three-stage/README.en.md)

On December 2, 2026, 15 models each played 20 public tasks. The archive covers 300 single bare attempts, 65 additional independent retries and 166 Harness attempts. Each has a recording, frame events and controller inputs. [Version history](../../docs/glossary.md)

## Results

![Single-attempt passes and mean progress for all 15 models](media/single-attempt-en.svg)

| Model ID | Passed / 20 | Mean progress |
| --- | ---: | ---: |
| gpt-6.2-astra | 13 | 69.2% |
| gemini-4-neon | 13 | 66.7% |
| gpt-6.2-sol | 12 | 66.7% |
| gemini-4-carbon | 12 | 65.8% |
| gpt-6.1-terra | 12 | 63.3% |
| gemini-4-hydrogen | 9 | 50.0% |
| kimi-k3.1-pro | 7 | 35.0% |
| claude-opus-5-5 | 6 | 30.0% |
| glm-5.4-or | 6 | 30.0% |
| grok-4.7 | 5 | 25.0% |
| minimax-m3.1-flash | 5 | 25.0% |
| qwen4-max | 4 | 22.5% |
| claude-sonnet-5-5 | 4 | 20.0% |
| deepseek-v4.1-flash-1017 | 1 | 5.0% |
| step-5 | 1 | 5.0% |

![Top-five pass counts across three conditions](media/top5-en.svg)

| Model ID | Single bare attempt | Independent retries | Harness | Harness − independent retries (passes) |
| --- | ---: | ---: | ---: | ---: |
| gpt-6.2-astra | 13 (69.2%) | 13 (70.8%) | 18 (90.0%) | +5 |
| gemini-4-neon | 13 (66.7%) | 18 (90.0%) | 16 (80.0%) | -2 |
| gpt-6.2-sol | 12 (66.7%) | 16 (85.8%) | 12 (61.7%) | -4 |
| gemini-4-carbon | 12 (65.8%) | 16 (84.2%) | 17 (85.0%) | +1 |
| gpt-6.1-terra | 12 (63.3%) | 14 (73.3%) | 14 (74.2%) | +0 |

## Method

Each decision exposes the last four marked frames, the task instruction in Chinese and the previous input. The model chooses one of seven button combinations (none, left, right, A, right+A, right+B or right+A+B) for 4, 8, 12, 16, 20 or 24 frames. Scoring events are hidden from the model.

| Tasks | Success and partial credit |
| --- | --- |
| J01–J04 · Jumping | Land in the target zone for half credit. Four consecutive grounded frames earn a pass. |
| H01–H04 · Hazard avoidance | Cross the line unharmed. Damage, death or a warp ends the attempt. |
| G01–G04 · Instructions | On G01/G03, avoid the marked coin and cross. On G02/G04, collect it for half credit, then cross. |
| P01–P04 · Planning | Hit the block, collect its mushroom and cross while powered, in order. Progress is 0.3333, 0.6667 or 1. |
| R01–R04 · Recovery | Cross the line with one life from the specified start. All four tasks count in the denominator. |

Fatal events take precedence. On timeout or early failure, completed steps retain their credit. Invalid model output scores zero. Each task contributes equally to mean progress. Independent retries (best-of-3) reuse the single bare attempt and stop at success. The Harness starts separately, sets visual subgoals, checks stalls and reflects on failures, with the same three-attempt cap. Each condition retains the best progress per task. [Case manifest](cases.json)

## Limitations

The public records support rescoring. Re-running the original model calls would also require the runner, emulator version, ROM and save-state hashes, calibration, prompts and serving settings. Start descriptions and instructions come from the v1 reference. Six frame budgets have supporting timeout traces. The others are historical reference limits. The 20 public tasks provide no held-out estimate.

<a id="verify"></a>

## Verification

From the repository root, run the standard-library scorer to check recorded outcomes, decision frames and progress before aggregation.

```sh
python3 archive/smb1-v2/score.py
```

[Frame records](results/2026-12-02/attempts.jsonl.gz) · [Summary](results/2026-12-02/summary.json)

<a id="media"></a>

## Data and recordings

The index covers all 531 attempts, including failures. Match its `video` field to the relative path inside the downloaded archive. [Download recordings](https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v1/smb1-v2-recordings.zip) · [Recording index](results/2026-12-02/recordings.csv) · [Archive checksum](results/2026-12-02/recordings.sha256) · [Gallery (Chinese captions)](gallery.md)
