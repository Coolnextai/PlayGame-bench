# 参与 RSIGames-PlayBench

以下为 SMB1 v1 的场景标定和成绩提交说明。请在 PR 中列出用例 ID、模拟器版本、ROM 与存档校验值、目标位置，并附参考轨迹、不操作、一直按右三种输入的复核结果。验收条件见[适配器协议](docs/adapter-spec.md)。公开材料请移除密钥、鉴权头、商业游戏文件及封存题的场景细节。

修改题目或规则时，同步更新[题库](smb1/cases.json)、判分器和涉及的测试，从仓库根目录执行 `python3 -m unittest discover -s smb1 -v`。改变可比较条件时请登记新版本。

提交成绩请按[提交与复核](benchmarks/smb1/archive/smb1-v1.md#提交与复核)准备材料。提议新游戏请先开 issue，说明如何固定版本、程序化复位、读取成功事件，以及第三方如何复现。
