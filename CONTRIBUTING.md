# 参与 RSIGames-PlayBench

当前评测采用 马力欧三关协议。外部参与者可以提交复核、更正和可复现实验材料，维护者审核后决定如何收录。[三关评测规范](benchmarks/smb1-three-stage/SPEC.md) · [逐局字段](benchmarks/smb1-three-stage/FIELDS.md)

## 准备三关评测复核材料

1. 从 [三关评测提交清单](benchmarks/smb1-three-stage/submission-template.json) 登记学习模型、基础与冻结阶段执行器、运行器及 Harness 版本、提示词、预算和冻结文件的校验值。
2. 逐局提供模型、关卡、阶段、局次、预热帧、得分回执、录像与操作日志。补跑需同时保留原局、故障证据与替代局。请注明缺失项及原因。
3. 附独立复算结果与代码版本。复核历史 1-1 数据时使用该批自己的[规范](benchmarks/world-1-1/SPEC.md)、[清单](benchmarks/world-1-1/submission-template.json)与[符合情况说明](benchmarks/world-1-1/conformance-2026-12-03.md)。

## 参与方式

- **复核成绩**：从仓库根目录运行 `make verify`。如有差异，请在 issue 中附上代码版本、评测名、用例或种子、实际输出与预期值。
- **修正文档或数据**：可提交 issue 或 PR。修改成绩时，请附可核对的逐局记录和复算方式，保留失败局与缺失字段。
- **提议新游戏或任务**：请说明固定游戏版本、复位到同一起点、读取成功事件和第三方复现的方法。[通用方法](docs/methodology.md)

修改判分规则时，同步更新该评测适用的用例清单、评分器和测试，再运行 `make test`。改变可比较条件时，在[版本表](docs/glossary.md)登记新版并保留旧成绩的复算方式。

## 文档语言与链接

项目首页、当前整关结果页与规范页、已归档的短任务结果页均提供中英文版本，页首互链。两版同步更新数字、局限、章节顺序和数据入口。通用说明、协议与档案以中文为主，技术字段保留英文。链接指向单语材料时标明目标语言。结果页跨语言共用英文锚点，如 `#results`、`#limitations`、`#media`。
