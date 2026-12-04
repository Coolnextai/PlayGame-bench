<div align="center">

# World 1-1

**English** · [简体中文](README.md)

[Leaderboard](#results) · [Frozen retests](#frozen-retests) · [Limitations](#limitations) · [Replays](#media)

</div>

The December 3, 2026 experiment compared single-episode play across 15 models, then retested rules from two learning models with one fixed in-game player. [Specification for new runs (v1.0.1)](SPEC.en.md)

## Results

All 45 bare runs stopped at the first Goomba (X=315, 6.17 points). This floor baseline cannot distinguish the models. With the basic Harness, **0/45** runs cleared. Only gemini-4-hydrogen averaged at least 25% progress. Open circles show individual scores and diamonds show means.

![Scores by model and start](../../docs/media/mario/basic-harness-en.svg)

Each band spans one quarter of the distance from X=40 to X=3161. Banding uses the **unrounded mean of the three progress fractions**. Models are alphabetical within each band. These three fixed timings describe performance on this panel only.

| Band | In-game model | Mean progress | Mean furthest X | Mean score | s1 / s2 / s3 | Score range | Clears |
| --- | --- | ---: | ---: | ---: | --- | --- | ---: |
| Q2 | gemini-4-hydrogen | 26.66% | 872 | 18.66 | 19.27 / 18.46 / 18.26 | 18.26–19.27 | 0/3 |
| Q1 | claude-opus-5-5 | 15.25% | 516 | 10.68 | 8.86 / 10.72 / 12.45 | 8.86–12.45 | 0/3 |
| Q1 | claude-sonnet-5-5 | 16.70% | 561 | 11.69 | 13.73 / 12.49 / 8.86 | 8.86–13.73 | 0/3 |
| Q1 | deepseek-v4.1-flash-1017 | 18.84% | 628 | 13.19 | 8.86 / 15.36 / 15.34 | 8.86–15.36 | 0/3 |
| Q1 | gemini-4-carbon | 22.45% | 741 | 15.71 | 15.70 / 15.70 / 15.74 | 15.70–15.74 | 0/3 |
| Q1 | gemini-4-neon | 24.21% | 796 | 16.95 | 19.27 / 15.79 / 15.79 | 15.79–19.27 | 0/3 |
| Q1 | glm-5.4-or | 14.64% | 497 | 10.25 | 9.46 / 8.86 / 12.43 | 8.86–12.43 | 0/3 |
| Q1 | gpt-6.1-terra | 20.72% | 687 | 14.50 | 12.47 / 15.34 / 15.70 | 12.47–15.70 | 0/3 |
| Q1 | gpt-6.2-astra | 22.43% | 740 | 15.70 | 15.34 / 16.06 / 15.70 | 15.34–16.06 | 0/3 |
| Q1 | gpt-6.2-sol | 22.39% | 739 | 15.67 | 15.32 / 15.70 / 15.99 | 15.32–15.99 | 0/3 |
| Q1 | grok-4.7 | 17.58% | 589 | 12.31 | 12.45 / 9.15 / 15.32 | 9.15–15.32 | 0/3 |
| Q1 | kimi-k3.1-pro | 19.96% | 663 | 13.97 | 15.74 / 12.45 / 13.73 | 12.45–15.74 | 0/3 |
| Q1 | minimax-m3.1-flash | 14.42% | 490 | 10.10 | 8.93 / 8.93 / 12.43 | 8.93–12.43 | 0/3 |
| Q1 | qwen4-max | 17.61% | 590 | 12.33 | 12.47 / 15.32 / 9.20 | 9.20–15.32 | 0/3 |
| Q1 | step-5 | 20.52% | 680 | 14.36 | 12.45 / 15.32 / 15.32 | 12.45–15.32 | 0/3 |

<a id="frozen-retests"></a>

### Retesting frozen rules

**DeepSeek (`deepseek-v4.1-flash-1017`) played in every condition below. It averaged 13.19 with the basic Harness (0/3 clears) and 98.50 with Astra’s ten-round rules, ckpt-r10 (3/3 clears).** The 85.31-point difference includes ten extra training episodes. At the matched five-round training budget, DeepSeek averaged 67.09 using Neon’s rules and 40.04 using Astra’s. Both cleared 0/3. All configurations were evaluated on starting timings s1–s3.

![DeepSeek basic Harness baseline 13.19. Three same-world retests per frozen checkpoint. Five rounds of training yielded 67.09 and 0/3 clears for Neon, and 40.04 and 0/3 for Astra. Ten rounds yielded 98.50 and 3/3 for Astra.](../../docs/media/mario/learning-layer-en.svg)

| Learning model | Training rounds · checkpoint | Same-world scores (s1 / s2 / s3) | Same-world clears | Cross-world zero-shot mean (2 runs) |
| --- | ---: | --- | ---: | ---: |
| DeepSeek basic Harness (no learned rules) | 0 | 8.86 / 15.36 / 15.34 | 0/3 | Pending |
| gemini-4-neon | 5 · `ckpt-r5` | 67.24 / 67.02 / 67.02 | 0/3 | 19.91 |
| gpt-6.2-astra | 5 · `ckpt-r5` | 40.04 / 40.04 / 40.04 | 0/3 | 19.76 |
| gpt-6.2-astra | 10 · `ckpt-r10` | 98.50 / 98.50 / 98.50 | 3/3 | 19.76 |

Across the three same-world starts, each Astra checkpoint produced identical scores on all three runs. The spread for Neon’s checkpoint was just 0.22 points. The 3/3 clears establish what happened on those starts. Reliability across a wider range of starting conditions remains open.

The cross-world holdout used warm-ups of 13 and 37 frames. All three checkpoints failed to clear. A basic Harness DeepSeek run on each of those starts is still needed to determine the direction of any transfer effect.

## Method

These results come from a separate Mario experiment using `gameagent / learning-layer-v2`. Its SMB1 runner uses `gym-super-mario-bros` and `nes-py` at 45 frames per second. Each run starts at X=40 with one life to reach the flag at X=3161. Bare and basic Harness runs use the same three starting timings.

In bare play the model reads the current state and chooses one fixed-duration action. The basic Harness hands control back at the first hazard and permits defensive moves in place while waiting for a decision. Its action history resets after each episode. S₁ − S₀ includes changes in action duration and the compound high jump as well as control logic.

The warm-ups were 11, 29 and 47 frames. An unfinished run earns 70 times its furthest valid progress fraction, capped at 69.9 points. A clear earns 80 points plus up to 5 for damage status and 15 for speed. Seed scores come from the two-decimal run index. Model IDs follow the original results summary. Per-run invocation dates and more precise serving revisions are unavailable.

[Three-tier protocol (中文)](../../docs/realtime-protocol-v2.md) · [Specification for new runs (v1.0.1)](SPEC.en.md) · [Evidence guide](collection.en.md)

## Limitations

[December 3 conformance record](conformance-2026-12-03.md) · [Roadmap](../../ROADMAP.md)

- The repository provides the run index, score checker and selected recordings. The original runner, basic Harness, rule-revision code and frame-level logs await publication. The experiment reports paired replays and frozen retests. The available records do not verify the counterexample checks and maintainer review shown in the framework diagram.
- Decision latency and the physics frame of the first effective input are missing. The bare failures therefore cannot be attributed to response speed.
- Each model played only three runs per condition. Small differences in the means do not establish a reliable ranking.
- The learning groups had five or ten extra training episodes. Isolating the contribution of learned rules requires a basic Harness control with the same ten practice episodes and rule extraction disabled.
- The cross-world comparison still needs two DeepSeek basic Harness runs, one at each warm-up of 13 and 37 frames.

<a id="verify"></a>

## Verification

Run from the repository root. The scorer reconstructs 111 unfinished scores from position and checks nine clear scores against finish ticks and allowed bonuses. Independent verification of a clear bonus still requires damage and final-power receipts.

```sh
python3 benchmarks/world-1-1/score.py --bands
```

<a id="media"></a>

## Data and recordings

These eight GIFs sample the published recordings. Each shows up to four seconds, with the score for the full episode. Select a preview to open the original MP4.

<table width="100%">
<thead><tr><th>Replay A</th><th>Replay B</th><th>What to look for</th></tr></thead>
<tbody>
<tr>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-bare-1-1-s1.mp4"><img src="../../docs/media/world-1-1/bare-gpt-6.2-astra-s1.gif" width="100%" alt="Astra · bare · 6.17"></a><br>
<strong>Astra · bare</strong><br>6.17 pts · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-bare-1-1-s1.mp4">MP4</a>
</td>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-basic-1-1-s1.mp4"><img src="../../docs/media/world-1-1/basic-gpt-6.2-astra-s1.gif" width="100%" alt="Astra · basic Harness · 15.34"></a><br>
<strong>Astra · basic Harness</strong><br>15.34 pts · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-basic-1-1-s1.mp4">MP4</a>
</td>
<td width="40%"><strong>Same model and start</strong><br>Both use 1-1 seed s1. With the basic Harness, Astra reached X=724, compared with X=315 in bare play.</td>
</tr>
<tr>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/hydrogen-basic-1-1-s1.mp4"><img src="../../docs/media/world-1-1/basic-gemini-4-hydrogen-s1.gif" width="100%" alt="Hydrogen · basic Harness · 19.27"></a><br>
<strong>Hydrogen · basic Harness</strong><br>19.27 pts · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/hydrogen-basic-1-1-s1.mp4">MP4</a>
</td>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-5-training-1-1.mp4"><img src="../../docs/media/world-1-1/learning-gpt-6.2-astra-train-5.gif" width="100%" alt="Astra v4 · training round 5 · 98.50"></a><br>
<strong>Astra v4 · training round 5</strong><br>98.50 pts · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-5-training-1-1.mp4">MP4</a>
</td>
<td width="40%"><strong>Leaderboard and training examples</strong><br>Left: seed s1 for the top basic Harness model by mean score. Right: DeepSeek’s first training clear with Astra rules, scored separately from retests.</td>
</tr>
<tr>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/neon-learning-5-blind-1-1-s1.mp4"><img src="../../docs/media/world-1-1/learning-gemini-4-neon-freeze-5-1-1-s1.gif" width="100%" alt="Neon ckpt-r5 · frozen retest · 67.24"></a><br>
<strong>Neon ckpt-r5 · frozen retest</strong><br>67.24 pts · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/neon-learning-5-blind-1-1-s1.mp4">MP4</a>
</td>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-5-blind-1-1-s1.mp4"><img src="../../docs/media/world-1-1/learning-gpt-6.2-astra-freeze-5-1-1-s1.gif" width="100%" alt="Astra ckpt-r5 · frozen retest · 40.04"></a><br>
<strong>Astra ckpt-r5 · frozen retest</strong><br>40.04 pts · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-5-blind-1-1-s1.mp4">MP4</a>
</td>
<td width="40%"><strong>Five training rounds each</strong><br>DeepSeek uses each frozen controller on 1-1 seed s1. It advanced farther with the Neon rules on this start.</td>
</tr>
<tr>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-10-blind-1-1-s1.mp4"><img src="../../docs/media/world-1-1/learning-gpt-6.2-astra-freeze-10-1-1-s1.gif" width="100%" alt="Astra ckpt-r10 · 1-1 · 98.50"></a><br>
<strong>Astra ckpt-r10 · 1-1</strong><br>98.50 pts · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-10-blind-1-1-s1.mp4">MP4</a>
</td>
<td width="30%" align="center" valign="top">
<a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-10-blind-1-2-s1.mp4"><img src="../../docs/media/world-1-1/learning-gpt-6.2-astra-freeze-10-1-2-s1.gif" width="100%" alt="Astra ckpt-r10 · 1-2 · 19.76"></a><br>
<strong>Astra ckpt-r10 · 1-2</strong><br>19.76 pts · <a href="https://github.com/Coolnextai/RSIGames-Play/releases/download/media-v2/astra-learning-10-blind-1-2-s1.mp4">MP4</a>
</td>
<td width="40%"><strong>Same frozen rules, different world</strong><br>After ten training rounds, DeepSeek cleared 1-1 on s1 and reached X=853 on 1-2 s1. The two worlds use different warm-ups.</td>
</tr>
</tbody>
</table>

**GIFs for all 120 runs**　[45 bare runs](replays/bare.md) · [45 basic Harness runs](replays/basic.md) · [30 training and frozen-rule runs](replays/learning.md)

DeepSeek first reached the flag in training round five with Astra’s v4 rules (98.50 points). With v4 frozen, it stopped at X=1825 on all three retest starts. Astra revised the rules to v5 in round seven. DeepSeek cleared rounds eight through ten using that same version, then cleared all three retest starts with v5 frozen.

<details>
<summary>Training scores and frozen-checkpoint retests</summary>

![DeepSeek scored 98.50 with Astra’s rules in training round five, averaged 40.04 on retest, and averaged 98.50 at the ten-round checkpoint.](../../docs/media/smb1-world-1-1/training-en.svg)

</details>

The index covers 120 runs: 45 bare, 45 with the basic Harness, 15 training episodes and 15 frozen-rule evaluations. The experiment reports operation logs and 30 fps recordings for all 90 bare and basic Harness runs, with the recordings passing ffprobe checks. The eight public videos were selected from all 120 runs: one bare, two basic Harness and five training or retest runs. Each CSV row includes the score, furthest X and original video SHA-256. [Per-run CSV](runs.csv)

[CSV field definitions](FIELDS.md) · [Checksums for eight recordings](recordings.sha256)
