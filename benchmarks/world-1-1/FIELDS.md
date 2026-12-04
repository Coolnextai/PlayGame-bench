# World 1-1 run index

The index covers 120 runs. Match each recording by `original_mp4_sha256`. Download the eight selected MP4s into one directory and check them with `shasum -a 256 -c /path/to/recordings.sha256` from that directory. [Run index](runs.csv) · [Checksums](recordings.sha256) · [Results](README.en.md) · [中文结果](README.md)

| Fields | Source and interpretation |
| --- | --- |
| `tier`, `model`, `decision_model`, `rule_model` | The 15-model summary and learning experiment report identify the roles. In the learning condition, the original `model` field names the rule author. DeepSeek makes the in-game decisions. |
| `phase`, `learning_rounds`, `rule_version` | The report identifies training rounds, same-world frozen retests and cross-world tests. The five-round snapshots are v4 (displayed as `ckpt-r5` for each rule author) and Astra’s ten-round snapshot is v5 (`ckpt-r10`). These aliases describe frozen evaluations only. Training rows retain their original rule labels. An empty rule model or version means the run used no learned rules. |
| `world`, `start_x`, `seed`, `train_seed`, `warmup_frames` | Each run starts at X=40. The evaluation protocol gives the same-world warm-ups of 11, 29 and 47 frames and the cross-world warm-ups of 13 and 37. For both models, training rounds 1–5 used 0, 6, 12, 18 and 24 frames. Training identifiers such as `warmup-6` describe timing. For Astra rounds 6–10, the supplied report records the starting world and position but omits the warm-up timing. Both training-seed and warm-up fields are therefore blank for those five runs. |
| `score`, `furthest_x`, `cleared`, `final_tick` | Scores and positions come from the run summaries and recording labels. Clear outcomes agree with the experiment report. Finish ticks for clears are from the recording HUD and report. DeepSeek cleared training rounds five and six with Astra’s rules in 1,295 ticks. Its later training clears and three v5 retest clears took 1,228. |
| `harness_version`, `mean_decision_latency_ms`, `first_input_frame` | The original harness revision and per-decision logs were unavailable. These fields are empty. Video frames at 30 fps cannot identify the exact first effective input in the 45 Hz physics timeline. |
| `published_video_url`, `original_mp4_sha256` | Eight selected runs link to the upstream media-v2 release. All 120 have digests for comparison with the source collection. The scoring index uses each original run once and omits duplicate showcase copies. |

## What can be recalculated

An unfinished run earns 70 times its furthest valid progress fraction, capped at 69.90. Progress starts at X=40 and ends at X=3161 in the primary test or X=2920 in the cross-world test. These inputs reproduce all 111 unfinished scores. A clear earns 80 points plus a status bonus (1.5, 3.5 or 5) and a speed bonus of up to 15. The speed bonus uses reference ticks of 1,600 in the primary test and 1,800 in the cross-world test. The nine clear scores are consistent with their finish ticks and a 3.5-point status bonus. Independent verification of that bonus requires the damage and final-power receipts. The script verifies consistency and does not infer those missing observations from the score.

[Historical conformance](conformance-2026-12-03.md) · [Evidence and inventory](collection.en.md) · [New submissions](SPEC.en.md)
