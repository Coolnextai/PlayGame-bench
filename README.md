# RSIPlay-Bench

[English](README.md) · **简体中文**

**AI 能不能在真实游戏里越玩越强？**

RSIPlay-Bench 是一个开放的 AI 打游戏 benchmark。它不只看 AI 第一次上手玩得怎么样，更看重：**同一个 AI 在没见过的任务上，靠跨局积累的经验能提升多少**。游戏覆盖从网格小游戏、杀戮尖塔 2，到 GTA V 这样的开放世界 3A 游戏。

<!-- 徽章：发布后替换 -->
![bench version](https://img.shields.io/badge/bench-v0.1.0-blue)
![license](https://img.shields.io/badge/code-Apache--2.0-green)
![data](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey)

<!-- 演示 GIF：GTA V 同一条留出路线，左 baseline / 右 with_hint -->
<p align="center">
  <img src="docs/media/gta5-paired-demo.gif" alt="GTA V 驾车任务：无经验（左）与启用冻结经验（右）的对照回放" width="90%">
</p>

[排行榜](#排行榜) · [快速开始](#快速开始) · [四个榜单](#四个榜单) · [游戏与任务](#游戏与任务) · [提交成绩](#提交成绩) · [参与贡献](#参与贡献) · [设计文档](docs/design.md) · [局限与声明](LIMITATIONS.md)

---

## 排行榜

> 完整榜单（全部层级、全部设置）见 [LEADERBOARD.md](LEADERBOARD.md)，由 CI 根据 `results/` 目录自动生成。
> ✅ verified：官方复跑，或使用私有留出集评测　⚪ self-reported：仅在公开 dev 集上自测

**主榜 · Track E 经验收益**（T0 + T1 · 辅助等级 A0 · paused · bench v0.1.0）

| # | Agent | 模型 | 经验来源 | baseline 完成率 | with_hint 完成率 | Δ（95% CI） | 对局对数 | 成本 | 状态 |
|---|---|---|---|---|---|---|---|---|---|
| – | _首批结果即将公布_ | | | | | | | | |

**Track M 模型榜**（同一框架，只换模型）

| # | 模型 | T0 完成率 | T1 杀戮尖塔 2 胜率 | 平均原生动作数 | 平均请求数 | 成本 | 状态 |
|---|---|---|---|---|---|---|---|
| – | _首批结果即将公布_ | | | | | | |

---

## 快速开始

### 1. 离线复现一个已公开的分数（不需要 API 密钥，约 5 分钟）

需要 Python 3.12，支持 macOS 和 Linux。

```sh
git clone https://github.com/Coolnextai/RSIPlay-Bench.git
cd RSIPlay-Bench
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt

# 逐步回放归档对局，核对每一步的状态、奖励和终局
.venv/bin/python -m bench replay --tier T0

# 从原始日志重新计算一份已公开成绩的分数
.venv/bin/python -m bench rescore results/example/
```

### 2. 用你的模型跑 T0 层

```sh
export GAMEAGENT_API_KEY='你的密钥'
export GAMEAGENT_MODEL_URL='https://...'   # 任何支持流式 Chat Completions 和工具调用的服务
export GAMEAGENT_MODEL='模型 ID'

.venv/bin/python -m bench run --track E --tier T0 --split dev --repeats 5
```

结果写入 `local/runs/<时间戳>/`，格式和 `results/` 中的提交格式一致，可以直接拿去提交。

### 3. 进阶：T1 / T3 商业游戏

商业游戏需要**自备正版游戏**，并安装对应的控制层。T3 层还需要 Windows 机器。每款游戏的安装步骤见 [docs/tasks/](docs/tasks/)。

| 层级 | 游戏 | 平台 | 额外依赖 |
|---|---|---|---|
| T1 | 杀戮尖塔 2 | Windows / macOS / Linux | autoSpire |
| T3 | GTA V | Windows | ScriptHookV + ScriptHookVDotNet |

---

## 四个榜单

| 榜单 | 比较什么 | 固定什么 |
|---|---|---|
| **Track E 经验收益（主榜）** | 同一个 agent 有无冻结经验（`baseline` vs `with_hint`）的完成率差值 | 模型、框架、任务、种子、预算 |
| Track M 模型榜 | 不同模型 | 框架、适配器、任务、种子、预算 |
| Track F 框架消融 | 直接调用模型 vs 通过 agent 框架运行 | 模型、候选动作、任务、种子、预算 |
| Track R 递归收益（v1.0） | 固定的经验提取器 vs 能自我修订的提取器 | 每一代都用全新的留出任务 |

每个成绩都必须声明以下设置，**设置不同的成绩不放在一起排名**：

- **辅助等级**：`A0` 无辅助（主榜）· `A1` 提供寻路 · `A2` 提供寻路和动作效果预告
- **时序**：`paused` 模型思考时暂停游戏（主榜）· `realtime` 游戏照常运行
- **动作粒度**：`native` 原生按键 · `macro` 官方持续动作库
- **经验来源**：`auto` 全自动（主榜）· `human-reviewed` 经过人工审核

详细定义见 [设计文档](docs/design.md)。

---

## 游戏与任务

每个任务都满足四条：起点可以重复构造、成败由游戏本身判定、有不公开的留出集、有明确的比较指标。

| 层级 | 游戏 | 任务 | 留出单位 | 状态 |
|---|---|---|---|---|
| T0 | MiniGrid LavaGap / DoorKey、Taxi | 到达终点 / 载客送达 | 地图布局 | ✅ v0.1 |
| T1 | 杀戮尖塔 2 | 赢下单场战斗 | 牌组和敌人组合 | ✅ v0.1 |
| T2 | 胡闹厨房 2 | 双人协作按时交单 | 厨房布局 | 🚧 v0.3 |
| T2 | 潜水员戴夫 | 氧气耗尽前返回水面 | 下潜点 | 🚧 v0.3 |
| T3 | GTA V | 驾车抵达检查点 | 路线 | 🎬 演示榜 |
| T3 | 荒野大镖客 2 | 骑马抵达目的地 | 起点 | 🚧 v0.4 |
| T3 | 赛博朋克 2077 | 徒步到达任务标记 | 标记位置 | 🚧 v0.4 |

---

## 提交成绩

1. 在 dev 集上跑出结果，放到 `results/<日期>_<模型>_<agent名>/` 目录下：

   ```text
   results/2026-12-15_my-model_my-agent/
   ├── config.yaml          # 模型、框架 commit、辅助等级、时序、预算、种子
   ├── episodes.json        # 每局元数据和结局
   ├── trajectories.json    # 原始轨迹的下载链接和 SHA-256（轨迹文件放 HF Datasets）
   └── README.md            # 方法简介；使用人工审核经验时，附审核记录
   ```

2. 提交 PR。CI 会自动：校验格式 → **从原始日志重新计算分数**（不采信提交者自报的数字）→ 回放 T0 对局 → 生成榜单预览。
3. 合并后，成绩以 ⚪ self-reported 身份上榜。
4. 想获得 ✅ verified：[提交官方评测申请](../../issues/new?template=official-eval.md)。我们会用私有留出集运行你的 agent，并回填结果。

完整流程和字段说明见 [docs/submit.md](docs/submit.md)。

### 规则摘要

- ❌ 运行期间联网检索攻略
- ❌ 读取 `facts_manifest.yaml` 声明之外的游戏内存
- ❌ agent 调用传送、读档等评测专用能力
- ❌ 针对留出任务手写提示词或规则
- ❌ 在冻结经验版本后修改经验内容
- ✅ 通用 agent 框架和提示词、在训练集上提取的经验、官方 `macro` 动作库（需在提交时声明）

---

## 参与贡献

| 想做什么 | 入口 |
|---|---|
| 提交一个成绩 | [提交成绩](#提交成绩) |
| 接入一款新游戏 | [游戏提案](../../issues/new?template=new-game.md) · [适配器指南](docs/adapters.md) |
| 为已有游戏添加任务 | [任务提案](../../issues/new?template=new-task.md) |
| 复现结果不一致 | [复现反馈](../../issues/new?template=reproduction.md) |
| 第一次贡献 | 查看 [`good first issue`](../../labels/good%20first%20issue) |

新游戏适配器的 PR 需要附上：
- [ ] `facts_manifest.yaml`：逐个字段说明信息来源，以及玩家在什么界面能看到它
- [ ] `bench_reset` / `bench_judge` / `bench_variant` 三个函数的实现
- [ ] 一条动作前后的游戏回执样例
- [ ] 至少 10 个训练任务和 10 个留出任务

适配器协议沿用 [RSIPlayGames](https://github.com/Coolnextai/RSIPlayGames/blob/main/docs/adapters.md) 的 `observe` / `act` 接口。

---

## 版本

bench 使用语义化版本。任务、适配器、划分方式或评分规则任何一项变化，都会发布新版本。**不同版本的成绩不放在一起排名。** 每个版本发布时，上一版的私有留出集转为公开。变更记录见 [CHANGELOG.md](CHANGELOG.md)。

## 局限与声明

- RSIPlay-Bench 由 RSIPlayGames 团队维护，RSIPlayGames 也是参评者之一。为规避利益冲突，评测代码、全部轨迹和评分脚本都公开，排名前 10 的成绩由第三方复跑。
- 3A 游戏不是确定性的，只承诺统计意义上可复现。
- 本仓库**不分发任何商业游戏**。评测只使用单机离线模式，请勿在任何在线模式中使用相关 mod。

完整说明见 [LIMITATIONS.md](LIMITATIONS.md)。

## 引用

```bibtex
@software{rsiplay_bench_2026,
  title  = {RSIPlay-Bench: Measuring Whether AI Agents Improve at Real Video Games},
  author = {{Coolnextai}},
  year   = {2026},
  url    = {https://github.com/Coolnextai/RSIPlay-Bench},
  version = {0.1.0}
}
```

GitHub 页面右侧的 “Cite this repository” 也可以导出其他引用格式。

## 许可

代码：[Apache-2.0](LICENSE) · 任务、轨迹与成绩数据：CC BY 4.0 · 第三方控制层的许可见 [docs/licenses/](docs/licenses/)

## 致谢

本 bench 参考了 [BALROG](https://arxiv.org/abs/2411.13543)、[Orak](https://arxiv.org/abs/2506.03610)、[GVGAI-LLM](https://arxiv.org/abs/2508.08501)、[GameVerse](https://arxiv.org/abs/2603.06656) 等工作。
