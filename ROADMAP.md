# 下一轮评测 · Next evaluation

v3 三关冻结盲测已发布，含 9 个模型、81 局盲测及可复算数据。[中文成绩](benchmarks/smb1-v3/README.md) · [English results](benchmarks/smb1-v3/README.en.md)

以下为历史 1-1 评测的待交付材料与采集计划。现有样本与后续实验分别发布。[历史符合情况 / Historical conformance](benchmarks/world-1-1/conformance-2026-12-03.md)

| 待解决的问题 / Question | 交付或验收条件 / Evidence needed |
| --- | --- |
| 第三方如何复跑？ / Repeat live runs | 发布运行器与基础 Harness 的不可变版本、依赖锁、复位方法与校验值、全部提示词、调用参数和一条从复位到结算的命令。Publish a pinned runner, Harness, dependencies, reset procedure, hashes, prompts, call settings and an end-to-end command. |
| 通关分与输入能否独立验证？ / Verify clear bonuses and inputs | 逐局公开按键流、编码、输入摘要、操作日志和终局回执，重放核验受伤与形态。学习档另附冻结文件、摘要、规则差异与配对回放。Publish frame inputs, digests, event logs, receipts and frozen controllers, then replay to verify. |
| 能否复核任意一局的完整录像？ / Inspect any full run | 依原始 SHA-256 发布 120 个唯一 MP4 的 Release 附件；现有 8 个公开下载和 120 段 GIF 继续可查。Publish all unique originals against the inventory. |
| 学习规则贡献多少？ / Isolate rule extraction | 固定 DeepSeek、起点、练习局数、回放试验次数、提示与调用预算，配对比较启用与关闭规则提取，分别报告五轮和十轮。Match player, practice, replay trials and inference budgets at both checkpoints. |
| 规则能否迁移到 1-2？ / Measure transfer | 为 DeepSeek 基础档补采预热 13、37 帧的两局，和各冻结控制器按相位配对。Collect the two missing basic Harness baselines. |
| v1.1 如何覆盖更多地形？ / Expand coverage | 为下一版预注册至少 10 个跨度更大的起跑相位并封存留出集。分别评估从 25%、50%、75% 处起跑的分段任务，独立报告各段。Preregister wider timings and separate segment tasks before collecting scores. |
| v1.1 如何分离动作和控制逻辑？ / Isolate the control loop | 将裸跑与基础档的原子动作、时长及组合权限对齐，只切换控制逻辑；记录逐次决策延迟与首个有效输入帧。Match the action interface and record decision latency and first input. |

历史跳转页最早于 **2027-06-04** 清理，届时先核对上游引用是否迁移。Legacy redirects remain until at least that date and until known upstream links have migrated.
