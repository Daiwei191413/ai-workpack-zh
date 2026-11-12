# OrCAD / Allegro PCB AI 工作流

用 **OrCAD Capture 做原理图、Allegro PCB Editor 做 PCB**。AI 帮忙整理约束、核对证据和归纳问题；连接、几何、规则和制造输出，以当前工程和 Cadence 原生结果为准。适用于新板、改板和只读审查，可按任务范围选择阶段。

这是可执行的人工与 AI 协作手册，附一个独立的输入版本校验工具。它不会自动画板、运行 Cadence、签批或投产。

| 从这里开始 | 用途 |
|---|---|
| [工作流](workflow.md) | 从工程基线到制造交接，按关卡执行 |
| [工程输入模板](templates/project-baseline.md) | 固定版本、工具、约束与范围 |
| [检查与问题记录](templates/review-record.md) | 记录连接、封装、布局、布线及原生检查 |
| [制造候选交接](templates/manufacturing-handoff.md) | 核对实际导出，分开 CAM 与人工放行 |
| [教学示例](examples/led-review.md) | 看一次只读任务怎样交付、怎样处理失效 |
| [版本校验工具](tools/baseline.py) | 用 SHA-256 比较明确列出的输入文件 |

## 开始使用

把目录保存到本地。在有文件访问能力的聊天中发送：

> 请读取本目录的 workflow.md，按 OrCAD Capture / Allegro PCB 流程处理。工程路径：【填写】；当前版本：【填写】；任务范围：【只读审查／只做 PCB／新板／制造候选】；目标：【填写】；交付目录：【填写】。先核对工程版本、原生工具和已有证据，按约定范围执行，标明通过、失败和未验证项。

在 Windows 上按实际安装与项目路径执行。个人工作约定为把工程副本、输出和临时资料放在 D 盘。公开示例不包含用户工程、量产库、供应商资料或私有配置。

## 可选：检测输入版本变化

需要 Python 3.9+，仅用标准库。以下从本目录运行；路径和文件名只是示例，替换成实际工程：

```powershell
python tools/baseline.py snapshot "D:/work/board-copy" "D:/work/evidence/inputs.json" design.dsn layout.brd
python tools/baseline.py verify "D:/work/board-copy" "D:/work/evidence/inputs.json"
```

清单只覆盖明确列入的文件；约束、外部库、参考资料若影响结论，也要纳入基线。输出目录应先存在。工具拒绝覆盖已有清单，返回码：0 为生成成功或输入匹配，1 为已列文件变更或缺失，2 为参数、路径或读取错误。匹配只证明这些文件与记录一致。

## 方法参考

- [Cadence PCB Design and Analysis](https://www.cadence.com/en_US/home/tools/pcb-design-and-analysis.html)：原生工具体系。具体菜单、命令与许可功能按本机版本核实。
- [kicad-pcb-ai-workflow R9.4](https://github.com/jackwang988/kicad-pcb-ai-workflow/commit/d2cc6fc9eabf9d096d7aedd3ab2929e0d1eb77b7)：参考了版本绑定、分阶段复验与制造候选隔离的方法。本文档和工具面向 Cadence 独立编写，没有引入其 KiCad 脚本或安装包。
