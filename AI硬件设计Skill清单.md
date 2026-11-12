# AI 硬件设计 Skill 清单

大家好，这里整理了 `Daiwei191413` 的 OrCAD / Allegro PCB AI Skill，以及保留上游来源和许可证的优秀开源项目 Fork，后续持续补充。

## 一、原创 OrCAD / Allegro Skill

### ① OrCAD / Allegro PCB AI 工作流｜Daiwei191413 原创

覆盖工程基线、Capture 原理图连接、Allegro 封装同步、布局布线、原生检查、制造候选和人工放行边界。

https://github.com/Daiwei191413/orcad-allegro-pcb-ai-workflow

### ② OrCAD 原理图评审专家｜Daiwei191413 原创

结合 Capture ERC、网表连接和芯片原厂资料，检查电源、复位、时钟、启动、接口保护和 ECO 连接差异。

https://github.com/Daiwei191413/orcad-schematic-review-skill

### ③ Allegro 封装库交接 Skill｜Daiwei191413 原创

支持 DRA、PSM、PAD 建库复核、固定版本交接、接收核验、隔离板刷新、保存重开和板级采纳回归。

https://github.com/Daiwei191413/allegro-library-handoff-skill

### ④ Allegro 制造候选审查 Skill｜Daiwei191413 原创

核对指定 BRD 的 artwork、钻孔、BOM、坐标、DNP、文件哈希和独立 CAM 回读，区分候选、工程批准和投产批准。

https://github.com/Daiwei191413/allegro-manufacturing-release-skill

## 二、优秀开源项目 Fork

以下仓库是合规 Fork，内容、原始来源和许可证均保留，不标注为原创。

### ① KiCad PCB AI 工作流｜上游 Jack 原创

覆盖 KiCad 原理图、PCB 布局布线、工程审核及制造交付。

Fork：https://github.com/Daiwei191413/kicad-pcb-ai-workflow  
上游：https://github.com/jackwang988/kicad-pcb-ai-workflow

### ② 嘉立创 EDA PCB AI 工作流｜上游 Jack 原创

辅助 PCB 设计流程、DRC 检查、Gerber/BOM 及制造规范审核。

Fork：https://github.com/Daiwei191413/jlceda-pcb-ai-workflow  
上游：https://github.com/jackwang988/jlceda-pcb-ai-workflow

### ③ AI 原理图评审专家｜上游 Jack 原创

结合芯片原厂手册检查电路，识别潜在问题并提供整改建议。

Fork：https://github.com/Daiwei191413/schematic-review-expert  
上游：https://github.com/jackwang988/schematic-review-expert

### ④ kicad-happy｜上游社区项目

支持解析 KiCad 工程文件，辅助原理图、PCB 和 Gerber 设计评审。

Fork：https://github.com/Daiwei191413/kicad-happy  
上游：https://github.com/aklofas/kicad-happy

## 三、Skill 安装方法

将以下指令发送给支持本地 Skills 的 AI Agent（如 Codex）：

> 请帮我安装这个 Skill：  
> https://github.com/Daiwei191413/orcad-allegro-pcb-ai-workflow  
> 先阅读 README.md 和 SKILL.md，检查安装目录、环境依赖，按项目说明完成安装和验证。

安装其他 Skill 时替换对应 GitHub 地址即可。Fork 是否能直接作为 Skill 使用，以其上游 README 和目录结构为准；“Fork 成功”不等于已经安装到本机。

## 四、使用边界

- AI 输出、脚本检查和 DRC 结果不是工程师签核。
- 封装库通过不等于目标 BRD 已采纳；必须在指定板上刷新、保存重开并回归。
- 制造候选不等于正式投产；下单、付款、工厂 EQ 和量产批准由人工完成。
- Fork 的原作者署名、许可证和第三方声明必须继续保留。
