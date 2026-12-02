# RSIGames-PlayBench

**English** · [简体中文](README.md)

RSIGames-PlayBench defines reproducible game tasks for comparing models under the same [RSIGames-Play framework](https://github.com/Coolnextai/RSIGames-Play). The framework observes the game and executes model actions. This repository fixes the tasks, budgets and scoring rules. The [Chinese specification](README.md) includes all 24 task instructions, the input submission format and the roadmap.

**v0.1 pilot.** The first suite targets NES Super Mario Bros. Scene calibration and emulator replay are in development. No official scores have been published.

| Ability | What counts as success |
| --- | --- |
| Jumping | Land in the marked area and stay grounded for eight consecutive frames. |
| Hazard avoidance | Cross the line without taking damage. |
| Instruction following | Collect or avoid the marked coin as instructed, then cross the line. Opposite instructions share a save state. |
| Planning | Hit the marked block, collect its mushroom and cross the line while powered up. |
| Recovery | Cross the line from a recoverable mistake. Report the difference from the matched control starts. |
| Level completion | Finish the level on a single life without warping. |

Each ability has two standard and two sealed holdout cases. Run five independent episodes per case. The pause track holds each action for four frames and pauses the emulator during inference. Report standard and holdout results separately. The recovery score uses the two impaired starts only. The full-suite composite weights holdout completion at 60%, standard completion at 25% and frame efficiency at 15%. Missing episodes or unresolved infrastructure faults block publication of affected scores.

The evaluator will replay per-frame controller inputs against pinned save states and derive events from RAM. The current Python scorer accepts evaluator-side events for offline rule checks. Run `python3 -m unittest discover -s smb1 -v` from the repository root. No ROM or model key is required for the tests.

[Case manifest](smb1/cases.json) · [Scorer and example](smb1/README.md) · [Adapter protocol](docs/adapter-spec.md) · [Contributing](CONTRIBUTING.md)
