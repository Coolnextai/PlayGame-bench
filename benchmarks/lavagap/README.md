# MiniGrid LavaGap · 动作保护开关对照

在同一张 LavaGap 地图（种子 24）重复游玩，路线提示均开启，每局最多 35 个原生动作。下表使用上游归档中的 `repeat/base-*` 和 `repeat/guard-*` 两组。每组各 10 局。

| 实验性动作保护 | 成功局数 | 耗尽预算 |
| --- | ---: | ---: |
| 关闭 | 8/10 | 2 |
| 开启 | 9/10 | 1 |

这个结果只覆盖一个起点。开启保护的十局共记录 0 次实际拦截，胜局差不能归因于拦截动作。逐局记录保留了保护开关、实际拦截次数、请求数和结果，模型服务版本未随这组记录发布。

[逐局结果](episodes.json) · [逐步游戏回执](native-steps.jsonl) · [模型动作记录](model-choices.jsonl) · [上游完整归档](https://github.com/Coolnextai/RSIGames-Play/tree/3481dcf1bb54b0976da094a037a2a79cea8b2db5/benchmarks/data) · [上游回放脚本](https://github.com/Coolnextai/RSIGames-Play/blob/3481dcf1bb54b0976da094a037a2a79cea8b2db5/benchmarks/replay.py)
