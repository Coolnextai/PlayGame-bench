# 2026-12-03 实验符合情况 · Historical conformance

这批记录按当时的配置采集。下表将已发表证据与 v1.0.1 逐项对照。新规范的结构化输入与 10 秒时限不能追溯认证。The December 3 runs form a separate historical cohort. Unknown conditions prevent direct pooling with new submissions. [规范](SPEC.md) · [Specification](SPEC.en.md) · [Results](README.en.md)

| 检查项 / Check | 可取得的证据 / Available evidence | 缺项与结论边界 / Limits |
| --- | --- | --- |
| 关卡与起点 / Starts | CSV 记录 1-1 的 11、29、47 帧，1-2 的 13、37 帧。Evaluation timings and level coordinates are indexed. | Astra 第 6–10 轮训练预热帧未知。Five training timings are missing. |
| 环境 / Runtime | 实验报告记载 45 Hz、gym-super-mario-bros、nes-py、一命制及帧预算。Reported setup only. | 缺运行器、Harness 精确提交、依赖锁与 ROM/复位摘要。Live reruns require pinned software and reset artifacts. |
| 观测 / Observations | 报告列出局部结构化字段。The report lists local structured state. | 没有完整请求记录，是否同时输入图像未知。A video HUD cannot establish the model’s input. |
| 调用 / Model calls | CSV 区分局内决策与局间学习模型。Player and learner IDs are indexed. | 缺完整提示词、服务端配置、原 HTTP 时限、延迟与首个输入帧。The 10-second deadline and response timing are unverified. |
| 动作 / Control | 记录了两档动作表、截停与待机规则。The documented action sets differ. | 缺 45 Hz 操作日志，无法独立核验每次交权。S₁ − S₀ includes both control and action changes. |
| 覆盖 / Panel | 45 裸跑、45 基础档、15 训练、9 同关复测、6 跨关复测。The index contains 120 distinct runs. | 固定三起点只描述这个面板。Bare runs share a floor. Cross-world evaluation has two starts. |
| 计分 / Scores | 111 局未通关由最远 X 复算。9 局通关按终局帧及合法状态奖励检查相容性。111 position reconstructions and 9 consistency checks. | 缺受伤次数与终局形态回执，无法独立确认通关状态分。No independent clear-bonus or input replay verification. |
| 录像与输入 / Media and input | 120 个原始 MP4 摘要与 120 段 GIF；8 部完整录像公开下载。All originals were decoded during ingestion. | 缺公开逐帧输入、输入摘要与逐局日志。MP4 digests identify video files only. |
| 学习截点 / Checkpoints | 原始标签 v4、v5 与各自作者、轮数可在索引核对。Model-specific rounds and labels are indexed. | 缺控制器文件、摘要、配对试验日志。Read-only execution and the effect of individual revisions await verification. |
| 配对归因 / Controls | DeepSeek 为同一局内模型，五轮与十轮结果分列。Training budgets are visible. | 缺等预算关闭提取组及 1-2 的两局基础档。Rule-extraction and transfer gains remain unresolved. |
| 补跑 / Retries | 索引记录已发布的逐局结果。Published outcomes are indexed. | 原请求与补跑关联未公开。Independent retry audit requires attempt logs. |

[数据来源](collection.md) · [Evidence guide](collection.en.md) · [待补材料与采集计划 / Roadmap](../../ROADMAP.md)
