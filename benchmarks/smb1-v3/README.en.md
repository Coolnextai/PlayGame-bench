# Mario v3 · Three-stage frozen retest

[简体中文](README.md) · [PlayBench](../../README.en.md)

Nine models first played Mario themselves, then wrote control rules for the same three stages. After six training episodes per stage, Gemini 4 Hydrogen played each frozen rule set at three starting timings. The 324 episodes comprise 81 baseline, 162 training and 81 frozen retests. No retest cleared a stage.

<a id="results"></a>

## Frozen performance and phase differences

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

Ranked by frozen H, the harmonic mean of the three stage means. ΔH is frozen H minus baseline H. The stages and starting timings match, but the executor changes, so the difference includes both executor and rule effects. Differences use unrounded aggregates. The original release score uses a display scale selected after collection and is retained for comparison.

![Baseline and frozen H for each learner](leaderboard-en.svg)

| Learner | 1-1 mean | 2-1 mean | 1-4 mean | Baseline display | Display Δ |
| --- | ---: | ---: | ---: | ---: | ---: |
| MiniMax M4 | 18.74 | 21.63 | 16.26 | 20.05 | +38.76 |
| Qwen4 Max | 30.32 | 11.66 | 16.07 | 38.79 | +13.56 |
| Gemini 4 Carbon | 21.66 | 10.80 | 16.39 | 19.79 | +27.63 |
| Step 5 | 23.31 | 10.45 | 16.10 | 31.05 | +16.15 |
| GLM 5.4 | 12.89 | 10.88 | 31.24 | 26.37 | +20.65 |
| DeepSeek Flash | 18.57 | 9.79 | 13.46 | 34.92 | +6.21 |
| Kimi K3.1 Pro | 17.64 | 9.75 | 13.78 | 28.71 | +12.15 |
| GPT-6.2 Astra | 21.26 | 9.21 | 10.61 | 46.00 | -8.08 |
| Claude Opus 5.5 | 3.56 | 7.35 | 16.32 | 35.01 | -15.19 |

Stage columns average the frozen episode scores. The last two columns use the original display scale.

<a id="limitations"></a>

### Interpreting rank intervals

¹ The 90% rank intervals reflect variation across starts for fixed rules. Each learner trained once per stage. Carbon, Step and GLM span about 0.12 frozen H points and form a close group in this batch. Within each learner and stage, resample three frozen episodes with replacement. Recompute H and ranks 5,000 times (seed 42), rank equal scores equally, and report the 5th and 95th percentile ranks. These intervals omit retraining variance. Overlap alone cannot establish equivalence.

<a id="replays"></a>

## Supplemental replay ledger

Of the 18 flagged episodes, 10 were training runs and 8 were frozen retests. The 17 boot-fallback originals scored 0 and never moved beyond x=40. The release replay scripts also check for a boot-fallback marker in the original operations log. The archive retains the original checkpoint summaries and replacement paths, but omits those 17 original operation logs. For Carbon 1-1 s2, six consecutive executor requests failed after a rejected action. Its original log and video are in superseded/carbon-1-1-s2/.

The archive’s scores.json lists each source directory. See code/experiments/smb1_v3_fixcheck/replay_interrupted_episodes.py for the boot-fallback predicate and complete_astra_qwen.py in the same directory for Qwen’s replays.

| Learner | Stage | Phase | Episode | Original | Reason | Pack | Warm-up | Included |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.5 | 1-1 | Training | r06-1-1 | 0.00 | Boot fallback | v8 | 40 | 3.43 |
| Claude Opus 5.5 | 1-1 | Frozen | eval_1-1_s1 | 0.00 | Boot fallback | v2 | 11 | 3.36 |
| Claude Opus 5.5 | 1-1 | Frozen | eval_1-1_s2 | 0.00 | Boot fallback | v2 | 29 | 3.97 |
| Claude Opus 5.5 | 1-1 | Frozen | eval_1-1_s3 | 0.00 | Boot fallback | v2 | 47 | 3.36 |
| Claude Opus 5.5 | 2-1 | Training | r02-2-1 | 0.00 | Boot fallback | v1 | 8 | 6.99 |
| Claude Opus 5.5 | 1-4 | Training | r03-1-4 | 0.00 | Boot fallback | v1 | 16 | 16.39 |
| Claude Opus 5.5 | 1-4 | Training | r05-1-4 | 0.00 | Boot fallback | v3 | 32 | 13.21 |
| Gemini 4 Carbon | 1-1 | Frozen | eval_1-1_s2 | 3.59 | Executor errors | v1 | 29 | 32.07 |
| Gemini 4 Carbon | 1-1 | Frozen | eval_1-1_s3 | 0.00 | Boot fallback | v1 | 47 | 15.32 |
| Gemini 4 Carbon | 2-1 | Training | r04-2-1 | 0.00 | Boot fallback | v1 | 24 | 10.88 |
| Gemini 4 Carbon | 2-1 | Training | r05-2-1 | 0.00 | Boot fallback | v1 | 32 | 10.21 |
| Gemini 4 Carbon | 1-4 | Training | r01-1-4 | 0.00 | Boot fallback | v0 | 0 | 12.89 |
| Gemini 4 Carbon | 1-4 | Training | r02-1-4 | 0.00 | Boot fallback | v0 | 8 | 13.53 |
| MiniMax M4 | 1-4 | Training | r04-1-4 | 0.00 | Boot fallback | v2 | 24 | 16.26 |
| MiniMax M4 | 1-4 | Frozen | eval_1-4_s2 | 0.00 | Boot fallback | v4 | 29 | 16.26 |
| Qwen4 Max | 2-1 | Training | r06-2-1 | 0.00 | Boot fallback | v5 | 40 | 8.81 |
| Qwen4 Max | 2-1 | Frozen | eval_2-1_s1 | 0.00 | Boot fallback | v3 | 11 | 10.88 |
| Qwen4 Max | 2-1 | Frozen | eval_2-1_s2 | 0.00 | Boot fallback | v3 | 29 | 11.32 |

Kimi froze v0 on 2-1 and 1-4 after some training reviews exhausted retries. All retests on those stages used v0. No Kimi episode carries a supplemental replay flag.

[Per-run evidence paths](replays.csv) · [Fields and join key](FIELDS.md)

## Offline verification

From the repository root run

~~~sh
make verify
python3 benchmarks/smb1-v3/score.py --ci
~~~

Open index.html in the extracted release to browse the included videos by learner, stage and phase. [Release](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-05) · [Protocol](SPEC.en.md) · [Per-run CSV](runs.csv)
