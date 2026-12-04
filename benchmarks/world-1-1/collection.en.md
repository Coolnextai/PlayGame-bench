# Data sources and verification scope

**English** · [简体中文](collection.md)

The December 3, 2026 release indexes 120 distinct episodes by original video SHA-256. Fifteen best-of-model copies and five showcase copies duplicate those originals. Count each original once. [Run index](runs.csv) · [Historical conformance](conformance-2026-12-03.md)

| Evidence | What you can verify |
| --- | --- |
| [Per-run CSV](runs.csv) | Filter by tier, player, rule author, phase, world and seed. There are 45 bare, 45 basic, 15 training, 9 same-world retests and 6 cross-world retests. Use the two-decimal seed scores for calculations. |
| [Recording inventory](recording-collection.csv) | Join on `original_mp4_sha256`. The source paths identify an original and optional best-of-model or showcase copies. These paths are inventory labels. |
| [Model summary](model-summary.source.json) | The original aggregate covers 90 bare/basic episodes. Individual scores here have one decimal place. A learning delta of +92.33 compares 98.50 with bare 6.17. The same-player basic reference is 13.19, a difference of 85.31 that includes ten extra training episodes. |
| [Representative MP4s](https://github.com/Coolnextai/RSIGames-Play/releases/tag/media-v2) and [release checksums](recordings.sha256) | Download the eight selected originals. From their directory run `shasum -a 256 -c /path/to/recordings.sha256`. The eight cover one bare, two basic and five learning episodes. |
| [Bare GIFs](replays/bare.md), [basic GIFs](replays/basic.md), [learning GIFs](replays/learning.md) | Each indexed run has a short excerpt. All 120 source originals decoded to the recorded frame count in the ingestion audit (H.264, yuv420p, 512 × 608, 30 fps). Exact 45 Hz controller input requires a frame log. |

## Training and frozen rules

DeepSeek played every learning episode. Both learners used warm-ups of 0, 6, 12, 18 and 24 frames in rounds 1–5. The following rule counts come from an unpublished experiment report. The CSV allows independent checks of scores and positions. Controller files and rule edits are pending.

| Training round | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Astra · number of rules | 0 | 4 | 5 | 6 | 7 |
| Neon · number of rules | 0 | 9 | 9 | 10 | 12 |

Astra’s fifth training episode cleared. DeepSeek reached X=1825 at all three retest starts with that frozen checkpoint. With Neon’s five-round checkpoint, DeepSeek reached X=3028–3038. Astra kept v4 in round six and used v5 in rounds seven through ten. The ten-round checkpoint cleared all three same-world starts. The labels `ckpt-r5` and `ckpt-r10` identify freeze rounds within a rule author. [Frozen retests](README.en.md#frozen-retests) · [Field dictionary](FIELDS.md) · [Roadmap](../../ROADMAP.md)
