# World 1-1 benchmark specification v1.0

**English** · [简体中文](SPEC.md)

The primary comparison changes the in-game model while keeping the basic single-episode Harness fixed. Bare play and frozen-rule retests are diagnostic tracks. World 1-1 v1.0 adopts the game and control parameters of the December 3, 2026 experiment. The original experimental protocol was numbered v2.0. [Results](README.en.md) · [Run index fields](FIELDS.md)

## Environment and starts

Use NES Super Mario Bros., `gym-super-mario-bros`, `nes-py` and `SIMPLE_MOVEMENT`. Physics runs continuously at 45 Hz. One life ends on a clear, death, fall or action-frame timeout. Idle warm-up frames vary the initial enemy timing.

| World | Start X | Flag X | Speed reference (ticks) | Action budget (ticks) | Warm-up frames, in seed order |
| --- | ---: | ---: | ---: | ---: | --- |
| 1-1, primary | 40 | 3161 | 1600 | 3600 | 11, 29, 47 |
| 1-2, zero-shot transfer | 40 | 2920 | 1800 | 3800 | 13, 37 |

The game runner, exact Harness revision, dependency versions, ROM and save-state hashes, full prompts and original model settings await publication. The archived records support offline scoring. Reproducing live calls at the original starts requires those missing artifacts.

## Observations and controls

The host supplies local state from NES memory. Observations include the physics tick, stage quarter, progress percentage, grounded flag, velocities, power level, damage count, stalled ticks, relative enemy position, pit distance and width, obstacle distance and height, and low-ceiling flag. Absolute X is reserved for scoring. The original records do not document additional model image inputs, image resolution or preprocessing. The 512 × 608 dimensions apply to the recording. See the [field dictionary and detection ranges (中文)](SPEC.md#observations).

| Action | Bare | Basic Harness |
| --- | --- | --- |
| Wait | `noop_15` | `noop_15` |
| Step back | `left_16` | `left_18` |
| Walk right | `right_24` | `right_24` |
| Run right | `right_run_36` | `right_run_45`, cruise for at most 120 frames |
| Short jump | `jump_short_14` | `jump_short_16` |
| High jump | `jump_high_28` | `jump_high_34`, with a 16-frame retreat and 16-frame run-up near a tall obstacle |
| Jump in place | `jump_up_12` | `jump_up_14` |

Bare play holds the current input until the action ends, then releases the buttons while waiting. The basic Harness tracks a subgoal and the last eight actions. After four cruise frames it hands control back on first entry into a hazard threshold: pit distance ≤32, enemy distance 0–48, obstacle distance ≤22, or a wall stall of at least 14 ticks. A new run command issued inside the danger zone proceeds. While waiting, only a stationary A jump is allowed when grounded and an enemy is −6 to 26 pixels away. The NES countdown freezes during the wait, physics continues, and the wall-clock cap is three times the action-frame budget.

For frozen rules, `reserve_45` and `reserve_90` authorize rule windows. Only the dodge channel operates outside a window. Train on 1-1 for up to ten rounds with a five-round checkpoint, at most six paired replay trials per round, at most twelve rules and at most 240 characters per condition. Freeze and hash the controller before retesting. [Rule channels and expression whitelist (中文)](SPEC.md#controls)

## Ranking, diagnostics and scoring

Rank basic Harness configurations by the arithmetic mean on the three 1-1 starts. Show seed scores, furthest X and clears out of three. Tied means share a rank. Compare bare runs on matching starts. Group frozen-rule diagnostics by player, rule author, practice budget and checkpoint. Report transfer separately. To attribute a gain to rule extraction, use a practice-matched control with extraction disabled. To attribute a transfer gain, use a matched baseline on 1-2.

Let `p = clamp((max_x − start_x) / (flag_x − start_x), 0, 1)`. Round to two decimal places, half up.

- Unfinished score: `min(69.90, round(70 × p, 2))`.
- Clear score: `80 + status_bonus + round(15 × min(1, reference_ticks / final_tick), 2)`. Without damage, the status bonus is 5 for a powered finish and 3.5 for a small finish. After damage it is 1.5.
- On 1-1, X=315 without a clear yields 6.17. An undamaged small finish in 1228 ticks yields 98.50.

## Execution and reporting

Use clean sessions. A complete configuration has at least one run at each designated timing: three on 1-1, two for a reported 1-2 transfer. Keep training separate. Mark missing planned runs or configurations as incomplete. Repeat a seed only for a documented infrastructure failure, retaining the original record and the retry linkage. Gameplay failures and invalid model actions count. Register request deadlines and elapsed waits. The original request timeout is unknown.

Report seed scores, mean, range and clear count with denominator. The published fixed starts form a finite panel. For a separate experiment on independently sampled timings, report a 95% Wilson interval for the clear rate and pair comparisons by timing. Any interval for the fixed panel must state the independent-binomial assumption. Register fresh, sealed timings for new blind tests. Additional worlds or segmented tasks require separate versioned results.

## Submission and review

Use the [manifest template](submission-template.json). Replace null placeholders with actual values or record the provider's reason for nondisclosure. For a learning configuration, register the rule model with the same fields as the decision model. Attach the complete prompts, dependency and source revisions, and hashes. Never include credentials or game ROMs.

Each submission contains `manifest.json`, `runs.csv`, `prompts/` and an `episodes/<run-id>/` directory per attempt. Learning submissions also include frozen controllers in `checkpoints/`. Each episode includes the 30 fps H.264 yuv420p recording, a frame-numbered action and control-source log, the physical-frame input sequence with its encoding and SHA-256, and a result receipt giving outcome, furthest X, finish tick, damage count, final form and score components. [Filenames and recording HUD requirements (中文)](SPEC.md#audit-files)

1. Check file digests, run mappings, environment and model configurations, matched starts, training budgets, freeze timing, and failures or retries.
2. Run `python3 benchmarks/world-1-1/score.py path/to/runs.csv` from the repository root. Check planned groups against the manifest as well as seed coverage within each observed group.
3. Verify input digests, replay in the pinned environment, and compare terminal events, position, finish ticks, damage, final form and button sources with receipts and recordings. Recalculate the status and speed bonuses.
4. Record the reviewer, revisions, verification scope and missing evidence. The published clear scores are consistent with the index. Full input replay verification is pending the original environment and receipts.

Version 1.0 separates the leaderboard from diagnostic tracks and specifies evidence for future submissions. Version changes affecting comparability must retain previous records and their scorer. [Version history](../../docs/glossary.md)
