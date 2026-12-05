# Mario v3 · Three-level blind evaluation

[简体中文](README.md) · [PlayBench](../../README.en.md)

Nine models learned control rules for Super Mario Bros. stages 1-1, 2-1 and 1-4. After training, the same Gemini 4 Hydrogen executor played three blind runs on each stage using each learner’s frozen rules. MiniMax M4 led with 58.81 points, followed by Qwen4 Max (52.35) and Gemini 4 Carbon (47.41).

| Rank | Model | Score | 1-1 mean | 2-1 mean | 1-4 mean |
| ---: | --- | ---: | ---: | ---: | ---: |
| 1 | MiniMax M4 | 58.81 | 18.74 | 21.63 | 16.26 |
| 2 | Qwen4 Max | 52.35 | 30.32 | 11.66 | 16.07 |
| 3 | Gemini 4 Carbon | 47.41 | 21.66 | 10.80 | 16.39 |
| 4 | Step 5 | 47.20 | 23.31 | 10.45 | 16.10 |
| 5 | GLM 5.4 | 47.02 | 12.89 | 10.88 | 31.24 |
| 6 | DeepSeek Flash | 41.13 | 18.57 | 9.79 | 13.46 |
| 7 | Kimi K3.1 Pro | 40.86 | 17.64 | 9.75 | 13.78 |
| 8 | GPT-6.2 Astra | 37.92 | 21.26 | 9.21 | 10.61 |
| 9 | Claude Opus 5.5 | 19.82 | 3.56 | 7.35 | 16.32 |

## Episodes and scoring

The release contains 81 baseline, 162 training and 81 frozen blind episodes. Each learner trained for six episodes per stage. Only the nine blind episodes per learner enter the ranking. None of the 81 blind episodes cleared a stage.

An unfinished episode earns 70 times the fraction of the stage traversed, rounded to two decimals and capped at 69.9. Progress uses the furthest recorded x position relative to the start (40) and goal (3161, 3193 or 2244 by stage). A clear earns 80 plus survival and speed points. The exact bonuses are in [the scorer](score.py).

Average the three blind scores within each stage at full precision. Take the harmonic mean H of the three stage means, with zero for any zero stage mean. The displayed score is 60H/19 up to H=19, then 60+40(H−19)/81. The scale was selected after this batch. Only the final display values are rounded. Stage columns retain their original units.

## Retest and recordings

Carbon’s original 1-1 s2 (3.59) had six consecutive executor request errors after a rejected action. Its replacement used the same frozen v1 rules, 29 warm-up frames and Hydrogen executor. The retest reached x=1470 and scored 32.07. Kimi used frozen v0 on 2-1 and 1-4 after some training reviews exhausted their retries.

[Download scores, recordings and source](https://github.com/Coolnextai/RSIGames-PlayBench/releases/download/mario-v3-2026-12-05/mario-v3-2026-12-05.zip). Extract the ZIP and open `index.html` to select any of the 324 included episodes. The original Carbon attempt is under `superseded/`. The CSV’s video paths are relative to the extracted archive.

## Reproduce the leaderboard

From the repository root run `python3 benchmarks/smb1-v3/score.py`. The script checks every included episode against its recorded position or clear bonuses before ranking the blind subset. [Per-run CSV](runs.csv) · [Historical World 1-1 leaderboard](../world-1-1/README.en.md)
