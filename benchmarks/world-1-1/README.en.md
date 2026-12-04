# World 1-1

**English** · [简体中文](README.md)

The December 3, 2026 experiment compared single-episode play across 15 models, then retested rules from two learning models with one fixed in-game player. [World 1-1 v1.0 specification](SPEC.en.md)

## Results

All 45 bare runs ended at the first Goomba at X=315 for 6.17 points. With the basic Harness, the 15 model means ranged from 10.10 to 18.66, with no clears. Open circles show individual runs and diamonds show three-run means. In descending order, gemini-4-carbon, gpt-6.2-astra and gpt-6.2-sol placed third through fifth at 15.71, 15.70 and 15.67, a spread of just 0.04 points.

![Mean basic Harness scores for all 15 models, with the bare mean of 6.17 marked by a dashed line](../../docs/media/mario/basic Harness-en.svg)

<details>
<summary>Mean scores, distances and individual runs for all 15 models</summary>

| Model | Basic harness mean | Mean furthest X | Seed scores (s1 / s2 / s3) |
| --- | ---: | ---: | --- |
| gemini-4-hydrogen | 18.66 | 872 | 19.3 / 18.5 / 18.3 |
| gemini-4-neon | 16.95 | 796 | 19.3 / 15.8 / 15.8 |
| gemini-4-carbon | 15.71 | 741 | 15.7 / 15.7 / 15.7 |
| gpt-6.2-astra | 15.70 | 740 | 15.3 / 16.1 / 15.7 |
| gpt-6.2-sol | 15.67 | 739 | 15.3 / 15.7 / 16.0 |
| gpt-6.1-terra | 14.50 | 687 | 12.5 / 15.3 / 15.7 |
| step-5 | 14.36 | 680 | 12.4 / 15.3 / 15.3 |
| kimi-k3.1-pro | 13.97 | 663 | 15.7 / 12.4 / 13.7 |
| deepseek-v4.1-flash-1017 | 13.19 | 628 | 8.9 / 15.4 / 15.3 |
| qwen4-max | 12.33 | 590 | 12.5 / 15.3 / 9.2 |
| grok-4.7 | 12.31 | 589 | 12.4 / 9.2 / 15.3 |
| claude-sonnet-5-5 | 11.69 | 561 | 13.7 / 12.5 / 8.9 |
| claude-opus-5-5 | 10.68 | 516 | 8.9 / 10.7 / 12.4 |
| glm-5.4-or | 10.25 | 497 | 9.5 / 8.9 / 12.4 |
| minimax-m3.1-flash | 10.10 | 490 | 8.9 / 8.9 / 12.4 |

</details>

For each model on the basic Harness, 0/3 starts cleared. As an illustration of sample size, the 95% Wilson interval under independent binomial sampling is 0–56.2% for 0/3 and 43.8–100% for 3/3. These starts are fixed timings. The intervals do not estimate performance across untested levels or arbitrary timings.

<a id="frozen-retests"></a>

### Retesting frozen rules

**DeepSeek (`deepseek-v4.1-flash-1017`) played in every condition below. It averaged 13.19 with the basic Harness (0/3 clears) and 98.50 with Astra’s ten-round rules, v5 (3/3 clears).** The 85.31-point difference includes ten extra training episodes. At the matched five-round training budget, DeepSeek averaged 67.09 using Neon’s rules and 40.04 using Astra’s. Both cleared 0/3. All configurations were evaluated on starting timings s1–s3.

![DeepSeek basic Harness baseline 13.19. Three same-world retests per frozen checkpoint. Five rounds of training yielded 67.09 and 0/3 clears for Neon, and 40.04 and 0/3 for Astra. Ten rounds yielded 98.50 and 3/3 for Astra.](../../docs/media/mario/learning-layer-en.svg)

| Learning model | Training rounds · version | Same-world scores (s1 / s2 / s3) | Same-world clears | Cross-world zero-shot mean (2 runs) |
| --- | ---: | --- | ---: | ---: |
| DeepSeek basic Harness (no learned rules) | 0 | 8.86 / 15.36 / 15.34 | 0/3 | Pending |
| gemini-4-neon | 5 · v4 | 67.24 / 67.02 / 67.02 | 0/3 | 19.91 |
| gpt-6.2-astra | 5 · v4 | 40.04 / 40.04 / 40.04 | 0/3 | 19.76 |
| gpt-6.2-astra | 10 · v5 | 98.50 / 98.50 / 98.50 | 3/3 | 19.76 |

Across the three same-world starts, each Astra checkpoint produced identical scores on all three runs. The spread for Neon’s checkpoint was just 0.22 points. The 3/3 clears establish what happened on those starts. Reliability across a wider range of starting conditions remains open.

The cross-world holdout used warm-ups of 13 and 37 frames. All three checkpoints failed to clear. A basic Harness DeepSeek run on each of those starts is still needed to determine the direction of any transfer effect.

## Method

These results come from a separate Mario experiment using `gameagent / learning-layer-v2`. Its SMB1 runner uses `gym-super-mario-bros` and `nes-py` at 45 frames per second. Each run starts at X=40 with one life to reach the flag at X=3161. Bare and basic Harness runs use the same three starting timings.

In bare play the model reads the current state and chooses one fixed-duration action. The basic Harness hands control back at the first hazard and permits defensive moves in place while waiting for a decision. Its action history resets after each episode.

The warm-ups were 11, 29 and 47 frames. An unfinished run earns 70 times its furthest valid progress fraction, capped at 69.9 points. A clear earns 80 points plus up to 5 for damage status and 15 for speed. Per-seed scores in the table are rounded to one decimal place. Model IDs follow the original results summary. Per-run invocation dates and more precise serving revisions are unavailable.

[Three-tier protocol (中文)](../../docs/realtime-protocol-v2.md) · [World 1-1 v1.0 specification](SPEC.en.md) · [Source evidence (中文)](collection.md)

## Limitations

- The repository provides the run index, score checker and selected recordings. The original runner, basic Harness, rule-revision code and frame-level logs await publication. The experiment reports paired replays and frozen retests. The available records do not verify the counterexample checks and maintainer review shown in the framework diagram.
- Decision latency and the physics frame of the first effective input are missing. The bare failures therefore cannot be attributed to response speed.
- Each model played only three runs per condition. Small differences in the means do not establish a reliable ranking.
- The learning groups had five or ten extra training episodes. Isolating the contribution of learned rules requires a basic Harness control with the same ten practice episodes and rule extraction disabled.
- The cross-world comparison still needs two DeepSeek basic Harness runs, one at each warm-up of 13 and 37 frames.

<a id="verify"></a>

## Verification

Run from the repository root. The scorer reconstructs 111 unfinished scores from position and checks nine clear scores against finish ticks and allowed bonuses. Independent verification of a clear bonus still requires damage and final-power receipts.

```sh
python3 benchmarks/world-1-1/score.py
```

<a id="media"></a>

## Data and recordings

The final five seconds show DeepSeek reaching the flag on seed s1 with Astra’s ten-round rules (v5).

![DeepSeek reaching the flag in a same-world retest with Astra’s ten-round rules](../../docs/media/smb1-world-1-1/astra-v5-flag-preview.gif)

| Comparison | Replays on the same starting seed, s1 (individual scores) |
| --- | --- |
| Astra plays in the first two clips. DeepSeek plays with Astra’s rules in the third. | [Bare 6.17](https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-bare-1-1-s1.mp4) · [Basic harness 15.34](https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-basic-1-1-s1.mp4) · [10 training rounds 98.50](https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-10-blind-1-1-s1.mp4) |
| Retest after 5 training rounds | [Neon 67.24](https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/neon-learning-5-blind-1-1-s1.mp4) · [Astra 40.04](https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-5-blind-1-1-s1.mp4) |
| Highest basic Harness mean | [Hydrogen 19.27](https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/hydrogen-basic-1-1-s1.mp4) |

DeepSeek first reached the flag in training round five with Astra’s v4 rules (98.50 points). With v4 frozen, it stopped at X=1825 on all three retest starts. Astra revised the rules to v5 in round seven. DeepSeek cleared rounds eight through ten using that same version, then cleared all three retest starts with v5 frozen. [Training round five](https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-5-training-1-1.mp4) · [Five-round retest on s1](https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-5-blind-1-1-s1.mp4) · [Cross-world test of the ten-round checkpoint](https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-10-blind-1-2-s1.mp4)

<details>
<summary>Training scores and frozen-checkpoint retests</summary>

![DeepSeek scored 98.50 with Astra’s rules in training round five, averaged 40.04 on retest, and averaged 98.50 at the ten-round checkpoint.](../../docs/media/smb1-world-1-1/training-en.svg)

</details>

The index covers 120 runs: 45 bare, 45 with the basic Harness, 15 training episodes and 15 frozen-rule evaluations. The experiment reports operation logs and 30 fps recordings for all 90 bare and basic Harness runs, with the recordings passing ffprobe checks. The eight public videos were selected from all 120 runs: one bare, two basic Harness and five training or retest runs. Each CSV row includes the score, furthest X and original video SHA-256. [Per-run CSV](runs.csv)

[CSV field definitions](FIELDS.md) · [Checksums for eight recordings](recordings.sha256)
