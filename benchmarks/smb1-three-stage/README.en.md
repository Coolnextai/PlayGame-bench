# Super Mario Bros. · Before and after self-learning

[简体中文](README.md) · [How to read the results](READING.en.md) · [PlayBench](../../README.en.md)

**Seven of nine models scored higher after self-learning.** Mean H across the nine models rose from 9.88 to 13.81, about 40%. The retest scored higher in 63 of 81 pairs matched by stage and starting time.

Each model first plays the three stages itself. During self-learning, it reviews each episode and revises control rules while Gemini 4 Hydrogen plays. After six practice episodes per stage, Hydrogen retests the frozen rules at the same three start timings. The score change includes the effects of switching both the rules and the player. This batch includes 81 baseline episodes, 162 training episodes and 81 frozen retests. No retest cleared a stage.

<a id="results"></a>

## Scores and gains after self-learning

![Baseline H, post-learning H, gain and gain rank for nine models](ranking-en.svg)

| Learner | Rank after learning | Baseline H | H after learning | ΔH | Gain rank | Relative change | Pairs up |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MiniMax M4 | 1 | 6.35 | 18.62 | +12.27 | 1 | +193% | 9/9 |
| Qwen4 Max | 2 | 12.28 | 16.58 | +4.29 | 5 | +35% | 9/9 |
| Gemini 4 Carbon | 3 | 6.27 | 15.01 | +8.75 | 2 | +140% | 8/9 |
| Step 5 | 4 | 9.83 | 14.95 | +5.12 | 4 | +52% | 9/9 |
| GLM 5.4 | 5 | 8.35 | 14.89 | +6.54 | 3 | +78% | 5/9 |
| DeepSeek Flash | 6 | 11.06 | 13.03 | +1.97 | 7 | +18% | 7/9 |
| Kimi K3.1 Pro | 7 | 9.09 | 12.94 | +3.85 | 6 | +42% | 8/9 |
| GPT-6.2 Astra | 8 | 14.57 | 12.01 | -2.56 | 8 | -18% | 3/9 |
| Claude Opus 5.5 | 9 | 11.09 | 6.28 | -4.81 | 9 | -43% | 5/9 |

“After learning” refers to the frozen retest in the protocol (`phase = blind` in the per-run CSV).

ΔH uses unrounded H values. Relative change is ΔH divided by baseline H. Each learner has nine stage-and-start pairs. A pair counts as up only when its retest episode score is strictly higher.

**MiniMax M4 led in both final score and gain.** Its H rose from 6.35 to 18.62, a gain of 12.27 points. Its final score was 2.93 times its baseline. MiniMax, Qwen and Step improved on all nine matched starts. Carbon went from 6.27 to 15.01, the second-largest gain. Astra had the highest baseline (14.57) and fell by 2.56. Claude fell by 4.81 despite scoring higher in five pairs. Counting wins gives equal weight to each start, while H depends on the size of the changes and the weakest stage.

Across learners, mean ΔH was +3.94 and median ΔH was +4.29. Baseline H and ΔH had a Pearson correlation of about −0.81. Baseline H is itself subtracted when computing ΔH, which limits what this association can tell us about learning ability.

| Learner | 1-1 mean | 2-1 mean | 1-4 mean | Baseline display | Display Δ | Frozen display | Frozen rank interval¹ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MiniMax M4 | 18.74 | 21.63 | 16.26 | 20.05 | +38.76 | 58.81 | 1–2 |
| Qwen4 Max | 30.32 | 11.66 | 16.07 | 38.79 | +13.56 | 52.35 | 1–5 |
| Gemini 4 Carbon | 21.66 | 10.80 | 16.39 | 19.79 | +27.63 | 47.41 | 2–5 |
| Step 5 | 23.31 | 10.45 | 16.10 | 31.05 | +16.15 | 47.20 | 2–5 |
| GLM 5.4 | 12.89 | 10.88 | 31.24 | 26.37 | +20.65 | 47.02 | 3–5 |
| DeepSeek Flash | 18.57 | 9.79 | 13.46 | 34.92 | +6.21 | 41.13 | 6–7 |
| Kimi K3.1 Pro | 17.64 | 9.75 | 13.78 | 28.71 | +12.15 | 40.86 | 5–8 |
| GPT-6.2 Astra | 21.26 | 9.21 | 10.61 | 46.00 | -8.08 | 37.92 | 7–8 |
| Claude Opus 5.5 | 3.56 | 7.35 | 16.32 | 35.01 | -15.19 | 19.82 | 9–9 |

Stage columns average the frozen episode scores. Display scores use the original scale selected after this batch.

<a id="limitations"></a>

### Interpreting rank intervals

¹ The 90% rank intervals reflect variation across starts for fixed rules. Each learner trained once per stage. Carbon, Step and GLM span about 0.12 frozen H points and form a close group in this batch. Within each learner and stage, resample three frozen episodes with replacement. Recompute H and ranks 5,000 times (seed 42), rank equal scores equally, and report the 5th and 95th percentile ranks. These intervals omit retraining variance. Overlap alone cannot establish equivalence.

<a id="gallery"></a>

## Median pair for each learner

For each learner, pair the three stages and three starting timings to obtain nine pairs. Sort them by frozen minus baseline episode score and select the fifth. Break ties by stage order (1-1, 2-1, 1-4), then by s1, s2, s3. Here Δ is a difference in episode scores. The leaderboard’s ΔH uses three-stage harmonic means.

Each pair shares a stage and start timing (warm-up frames in parentheses). The learner plays on the left and Hydrogen uses its frozen rules on the right, so the difference includes both changes. Each preview samples 32 evenly spaced frames from the first to the last recorded frame so you can compare routes. Captions give the recorded episode score, furthest x and percentage of the stage traversed.

| Case | Baseline · learner plays | Frozen retest · Hydrogen plays |
| --- | --- | --- |
| **MiniMax M4**<br>2-1 · s3 (47 frames)<br>Δ +9.08 | ![MiniMax M4 2-1 s3 baseline](media/minimax-2-1-s3-baseline.gif)<br>**9.86** · x=484 (14.1%) | ![MiniMax M4 2-1 s3 frozen](media/minimax-2-1-s3-frozen.gif)<br>**18.94** · x=893 (27.1%) |
| **Qwen4 Max**<br>1-4 · s1 (11 frames)<br>Δ +2.48 | ![Qwen4 Max 1-4 s1 baseline](media/qwen4-max-1-4-s1-baseline.gif)<br>**13.59** · x=468 (19.4%) | ![Qwen4 Max 1-4 s1 frozen](media/qwen4-max-1-4-s1-frozen.gif)<br>**16.07** · x=546 (23.0%) |
| **Gemini 4 Carbon**<br>1-4 · s2 (29 frames)<br>Δ +4.77 | ![Gemini 4 Carbon 1-4 s2 baseline](media/gemini-4-carbon-1-4-s2-baseline.gif)<br>**11.62** · x=406 (16.6%) | ![Gemini 4 Carbon 1-4 s2 frozen](media/gemini-4-carbon-1-4-s2-frozen.gif)<br>**16.39** · x=556 (23.4%) |
| **Step 5**<br>1-1 · s2 (29 frames)<br>Δ +3.48 | ![Step 5 1-1 s2 baseline](media/step-5-1-1-s2-baseline.gif)<br>**15.61** · x=736 (22.3%) | ![Step 5 1-1 s2 frozen](media/step-5-1-1-s2-frozen.gif)<br>**19.09** · x=891 (27.3%) |
| **GLM 5.4**<br>1-1 · s1 (11 frames)<br>Δ +8.68 | ![GLM 5.4 1-1 s1 baseline](media/glm-5.4-1-1-s1-baseline.gif)<br>**3.77** · x=208 (5.4%) | ![GLM 5.4 1-1 s1 frozen](media/glm-5.4-1-1-s1-frozen.gif)<br>**12.45** · x=595 (17.8%) |
| **DeepSeek Flash**<br>1-4 · s3 (47 frames)<br>Δ +0.57 | ![DeepSeek Flash 1-4 s3 baseline](media/deepseek-flash-1-4-s3-baseline.gif)<br>**13.09** · x=452 (18.7%) | ![DeepSeek Flash 1-4 s3 frozen](media/deepseek-flash-1-4-s3-frozen.gif)<br>**13.66** · x=470 (19.5%) |
| **Kimi K3.1 Pro**<br>2-1 · s1 (11 frames)<br>Δ +4.31 | ![Kimi K3.1 Pro 2-1 s1 baseline](media/kimi-k3.1-pro-2-1-s1-baseline.gif)<br>**5.15** · x=272 (7.4%) | ![Kimi K3.1 Pro 2-1 s1 frozen](media/kimi-k3.1-pro-2-1-s1-frozen.gif)<br>**9.46** · x=466 (13.5%) |
| **GPT-6.2 Astra**<br>2-1 · s3 (47 frames)<br>Δ -2.49 | ![GPT-6.2 Astra 2-1 s3 baseline](media/gpt-6.2-astra-2-1-s3-baseline.gif)<br>**10.88** · x=530 (15.5%) | ![GPT-6.2 Astra 2-1 s3 frozen](media/gpt-6.2-astra-2-1-s3-frozen.gif)<br>**8.39** · x=418 (12.0%) |
| **Claude Opus 5.5**<br>2-1 · s1 (11 frames)<br>Δ +0.71 | ![Claude Opus 5.5 2-1 s1 baseline](media/claude-opus-5-5-2-1-s1-baseline.gif)<br>**6.64** · x=339 (9.5%) | ![Claude Opus 5.5 2-1 s1 frozen](media/claude-opus-5-5-2-1-s1-frozen.gif)<br>**7.35** · x=371 (10.5%) |

To watch the full recordings, extract the release, open index.html and select the learner, stage, start and phase listed above. [Release](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-05)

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
make charts
python3 benchmarks/smb1-three-stage/score.py --ci
~~~

Open index.html in the extracted release to browse the included videos by learner, stage and phase. [Release](https://github.com/Coolnextai/RSIGames-PlayBench/releases/tag/mario-v3-2026-12-05) · [Protocol](SPEC.en.md) · [Per-run CSV](runs.csv)
