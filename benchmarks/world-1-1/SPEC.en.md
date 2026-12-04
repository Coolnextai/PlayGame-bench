# World 1-1 benchmark specification v1.0.1

**English** · [简体中文](SPEC.md)

World 1-1 implements the [cross-game real-time protocol v2.0 (中文)](../../docs/realtime-protocol-v2.md) for Mario. Version 1.0.1 defines the observation interface, request deadline and progress bands for new runs. The December 3, 2026 results have a separate [conformance record](conformance-2026-12-03.md).

## Runtime environment

Pin the runner, basic Harness, dependency versions, ROM digest and reset procedure for each comparison. Publish the available implementations and configuration with the manifest. Fix prompts, sampling and inference budgets across the comparison. Vary only the model role specified for the track. Report runs with a different or unpinned environment separately.

## Worlds and starting timings

Use NES Super Mario Bros., `gym-super-mario-bros`, `nes-py` and `SIMPLE_MOVEMENT`. Physics runs continuously at 45.0 Hz. Each run has one life and ends at the flag, on death or falling into a pit, or when the action-frame budget runs out. Idle warm-up frames set the initial enemy timing.

| World | Use | Start → flag X (span) | Speed reference | Action-frame limit | Sealed evaluation timings |
| --- | --- | --- | ---: | ---: | --- |
| 1-1 | Primary, three fixed timings | 40 → 3161 (3121) | 1600 | 3600 | eval_1-1_s1 / s2 / s3 use 11 / 29 / 47 warm-up frames |
| 1-2 | Zero-shot transfer, separate two-run mean | 40 → 2920 (2880) | 1800 | 3800 | eval_1-2_s1 / s2 use 13 / 37 warm-up frames |

<a id="observations"></a>

## Observations available to the model and rules

Supply only the structured local NES state below to the in-game model and frame rules. Exclude images, absolute coordinates, memory dumps and the recording HUD. The host retains absolute X for scoring and audit. Tier 1 may also use the last eight steps and its subgoal. Tier 2 may use its authorized control window. Set the manifest observation format to `structured-only`.

| Fields | Meaning, units and defaults |
| --- | --- |
| `tick` | Current physics frame. |
| `stage_phase`, `progress_pct` | Stage quarter and progress percentage (0–100). |
| `on_ground`, `vx`, `vy` | Grounded flag (1/0), horizontal and vertical velocities. |
| `power_level`, `hurt_count` | Form (0 small, 1 big, 2 fire) and cumulative damage count. |
| `stagnant_ticks` | Frames since the last increase in furthest X. |
| `nearest_enemy_dx`, `nearest_enemy_dy` | Relative horizontal and vertical distance to the nearest active enemy within −20 to 160 horizontal pixels. Ignore flattened enemies. Use horizontal distance 999 when none qualifies. |
| `pit_dx`, `pit_width` | Distance to and width of the nearest gap within 132 pixels ahead. Defaults are 999 and 0. |
| `obs_dx`, `obs_height` | Distance to and height of the nearest solid obstacle within 104 pixels ahead. Height ranges from 1 to 4 tiles. Defaults are 999 and 0. |
| `ceil_low` | Low brick ceiling overhead (1/0). |

<a id="controls"></a>

## Actions and control by tier

**Tier 0 (bare)** selects one fixed-duration action. While a request is pending, finish the action and release all buttons (NOOP). There is no hazard handoff or dodge. **Tier 1 (basic Harness)** tracks the last eight steps and a subgoal, resetting both each episode.

| Action | Tier 0 | Tier 1 | Tier 1 execution |
| --- | --- | --- | --- |
| Wait | `noop_15` | `noop_15` | Idle for 15 frames. |
| Step back | `left_16` | `left_18` | Move left for 18 frames to make room for a run-up. |
| Walk right | `right_24` | `right_24` | Advance for 24 frames, handing off at the first hazard. |
| Cruise right | `right_run_36` | `right_run_45` | Run for up to 120 frames, handing off at the first hazard. |
| Short jump | `jump_short_14` | `jump_short_16` | Jump right for 16 frames over obstacles 1–2 tiles high. |
| High jump | `jump_high_28` | `jump_high_34` | Clear pipes 2–4 tiles high or wide gaps. Near a tall obstacle, retreat 16 frames, run up for 16, then jump for 34. |
| Jump in place | `jump_up_12` | `jump_up_14` | Jump vertically for 14 frames. |

After four cruise frames, Tier 1 stops and hands control back on first entry into any threshold: `pit_dx ≤ 32`, `0 ≤ nearest_enemy_dx ≤ 48`, `obs_dx ≤ 22`, or a wall stall with `stagnant_ticks ≥ 14`. If the model chooses to run while already within a threshold at dispatch, let that command proceed.

While waiting in Tier 1, default to NOOP and freeze the NES 400-second countdown. Physics continues. Allow an A-only defensive jump only when grounded and `−6 ≤ nearest_enemy_dx ≤ 26`. Horizontal velocity must be zero and furthest X must not increase during this defense. Cap total elapsed physics frames at `3 × tick_limit` (10800 on 1-1).

**Tier 2** uses `learning-layer-v2`. Fix the in-game model within a comparison and register the between-episode rule author separately.

- The online model issues `reserve_45` or `reserve_90` to open a frame-rule window. Outside the window only `dodge` may act. Advance and offensive jumps require authorization.
- The channels are `dodge` (avoid danger), `offense` (clear obstacles or stomp enemies) and `move` (advance). Higher priority preempts lower priority. Release A on the first frame between consecutive jumps.
- Disable built-ins in rule expressions (`__builtins__ = {}`). The function allowlist is `abs, min, max, sqrt, clamp, sign, floor, ceil, fmod`.
- Train for at most ten 1-1 episodes with an additional checkpoint after round five. Allow up to six paired replay trials at the same start per round, twelve frame rules per controller and 240 characters per condition. Identify the five- and ten-round checkpoints by rule author and `ckpt-r5` or `ckpt-r10`. Freeze and hash the controller (SHA-256) before read-only retests.

## Leaderboard and diagnostic tracks

| Track | Fixed conditions | Report |
| --- | --- | --- |
| Basic Harness · primary | Tier 1, reset per episode. Fix implementation, prompts, budget and three start timings. Vary the player model. | Group by mean progress. Report seed scores, mean, range, furthest X and clears with denominator. |
| Bare · diagnostic | Pair Tier 0 to Tier 1 by player model and start. | Report paired differences and their mean. S₁ − S₀ includes control logic, action duration and compound moves. A common floor score serves only as a baseline. |
| Frozen rules · diagnostic | Fix the player model and group by rule author, training budget and checkpoint. | Report rounds five and ten separately. Report 1-2 transfer over two starts separately. Claims about rule extraction require an equal-practice control with extraction disabled. Transfer gains require a same-start baseline. |

Take the unrounded arithmetic mean of per-run progress fractions `p` defined below. Q1 covers [0%, 25%), Q2 [25%, 50%), Q3 [50%, 75%) and Q4 [75%, 100%]. Show bands in descending order and models alphabetically within each band. Leave incomplete panels unbanded. Bands describe distance covered. Statistical differences between models require separate evidence.

## Episode scoring and calibration

Use `p = clamp((max_x − start_x) / (goal_x − start_x), 0, 1)` with the world-specific flag and speed reference. Round decimal scores half up to two places. [Scorer](score.py)

| Outcome | Calculation |
| --- | --- |
| Unfinished | `min(69.90, round(70 × p, 2))` |
| Clear | `80 + status_bonus + round(15 × min(1, ref_clear_ticks / final_tick), 2)` |
| Status bonus | Use `hurt_count` and `final_power_level`. An undamaged big or fire finish earns 5. An undamaged small finish earns 3.5. A finish after a damage downgrade earns 1.5. |

On 1-1, staying at X=40 scores 0. An unfinished run reaching X=315 scores 6.17. An undamaged small finish in 1228 ticks scores 80 + 3.5 + 15 = 98.50. [Results and component evidence](README.en.md)

## Execution, retries and statistics

- Use independent sessions per model, track and frozen checkpoint. Run at least one episode on each of s1, s2 and s3 for 1-1, and both s1 and s2 if reporting 1-2. Each submission represents a complete paired panel. Report training separately and explain missing planned starts.
- Retry only a documented network or service failure at the original start, retaining the original attempt, reason and retry link. Count gameplay deaths, exhausted budgets, invalid model output and invalid actions by their actual outcome. For each in-game request, start a monotonic 10.0-second deadline at dispatch. Keep physics running. Discard late responses, do not retry the expired request, and log its ID, elapsed wait and physics tick. Release expired inputs and continue under the tier's standby rules. Use a fresh observation for the next decision. Declare and fix a separate deadline for between-episode calls.
- Publish individual scores, arithmetic mean, range and clears with denominator. The three fixed starts form a finite panel. For additional independently sampled random starts, give a 95% Wilson interval for clear rate. Report paired differences on common starts. State the independent-binomial assumption if illustrating intervals for the fixed panel.
- Published starts support verification. Preregister and seal fresh starts for blind evaluation. Report expanded start sets, segment tasks and new levels under a separate version.

<a id="audit-files"></a>

## Evidence per episode

| Run file | Requirements |
| --- | --- |
| `video.mp4` | Full-length H.264 yuv420p at 512 × 608, 30 fps. Top HUD shows model group, physics frame, furthest X and live score. Bottom HUD shows LEFT, RIGHT, B RUN, A JUMP, remaining reservation frames (RSV) and current control source (online command ID, handoff, standby or rule ID). |
| `operations_log.jsonl` | Record the physics frame and scene coordinates for every input change, command acceptance, hazard handoff, stationary dodge and rule trigger. |
| `result.json` | Record outcome and reason, furthest X, score components and `input_sha256` over the frame-by-frame input sequence. |

Use the MP4 digest to identify a recording, the input digest to verify the input stream and the frozen-file digest to identify a controller.

## Submission and maintainer review

Copy the [manifest template](submission-template.json). Record immutable runner and Harness revisions, dependencies and game-file digests. For each applicable model role, record provider, ID, serving revision, invocation date, temperature, reasoning mode, sampling parameters and timeout. Explain provider nondisclosure. Include the complete prompts with role, filename, version and SHA-256. Exclude ROMs, keys and authorization headers.

```text
manifest.json                 # one configuration and a complete paired panel
runs.csv                      # columns defined in FIELDS.md
prompts/                      # player, learner and controller prompts as applicable
episodes/<run-id>/
  video.mp4
  operations_log.jsonl        # button, source and event changes by physics frame
  inputs.jsonl                # controller input every physics frame, including releases and waits
  result.json                 # outcome, finish tick, position, damage, form, components and input digest
checkpoints/                  # read-only learned controllers and SHA-256
```

1. Check the manifest, model roles, digests and observation/action interfaces. Map each CSV row to its directory. Check failures, retries, starting phases, training budget, freeze timing and group counts. [Field dictionary](FIELDS.md)
2. Run `python3 benchmarks/world-1-1/score.py path/to/runs.csv` from the root. It checks score consistency, duplicate records and seed coverage within groups present. Compare the groups present against all planned groups separately.
3. Validate input digests using the declared encoding. Replay inputs in the pinned environment, compare the terminal event, furthest X, finish tick, damage and final form, and independently calculate status and speed bonuses. Spot-check the recording's input and control-source displays against the frame log.
4. Record reviewer, revisions, scope and missing evidence. Distinguish score consistency from verified input replay. [Contributing (中文)](../../CONTRIBUTING.md)

## Version history

Version 1.0 collected the full-level parameters and scoring rules. Version 1.0.1 fixes structured observations, the ten-second player deadline and progress bands. Report different execution conditions separately. Preserve the previous record and scorer when observations, actions, environment, prompts, starts, budgets or scoring change. [Original v1.0](https://github.com/Coolnextai/RSIGames-PlayBench/blob/d8163ed8009437240bee46db94fc7337816fdffa/benchmarks/world-1-1/SPEC.en.md) · [Version table](../../docs/glossary.md)
