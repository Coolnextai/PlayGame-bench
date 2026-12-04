# smb1-v1 归档 · 离线事件判分

这里保存 24 题提案和事件判分器，供复核历史规则。该版没有正式榜单。已实测题集见[20 道公开短任务](../../benchmarks/short-tasks/README.md)。

[完整评测标准](spec.md) · [机器可读清单](cases.json) · [回放适配器协议](replay-protocol.md)

`smb1-v1` 有 24 道题，每题 5 局。每行用例依次给出 ID、集合、原版关卡（留出题为 `null`）、场景组、复位条件、指令、规则、初始帧预算。标准集与留出集各 60 局，恢复能力只计 R02 和 R04，R01 和 R03 单列为对照。

## 运行离线判分器

从本仓库根目录运行。输入是评测方从回放中导出的事件，下面用一条合成轨迹检查规则。H01 会在第 2 帧因受伤判负。

```sh
echo '{"suite":"smb1-v1","runs":[{"case":"H01","repeat":1,"frames":[{"frame":1,"flags":[]},{"frame":2,"flags":["hurt"]}]}]}' > trace.json
python3 archive/smb1-v1/score.py trace.json
python3 -m unittest discover -s archive/smb1-v1 -v
```

每个游戏帧有连续的 `frame`（从 1 起）和 `flags` 数组，事件语义见[协议](replay-protocol.md)。`land` 在目标区连续着地 8 帧后确认，报告这一段的首次着地帧。致命事件与成功事件同帧时先判失败。

正常记录的 `status` 默认为 `ok`。模型错误用 `model_invalid`，基础设施故障用 `infra_fault`，两者都附非空 `reason` 和出错前的帧记录（可以为空）。同一用例与重复编号按发生顺序排列，只能在基础设施故障后重跑，最多两次。报告保留各次尝试。证据不足或故障未补齐时，对应分数为 `null`。

`--references reference_frames.json` 接受以全部 24 个用例 ID 为键、参考帧数为值的 JSON 对象，参考值须在各题预算内。两套题全部完成后才计算帧效率与综合分。报告按集合列出完成率、能力分和 95% 区间，按题目聚类重抽 10,000 次；同一道题的五局始终一起抽取。

公开提交使用[逐帧手柄输入格式](spec.md#提交格式)。本版本无法从手柄输入生成可信事件，离线判分输出仅用于检查规则。旧版 72 局数据可使用[对应提交的判分器](https://github.com/Coolnextai/RSIGames-PlayBench/tree/e8c229dd8021184a9c641734ada202196216fa10/smb1)复算。
