<div align="center">
  <img src="assets/logo.jpeg" width="140" alt="SCUT SKILL Logo" />
  <h1>awesome-schoolwork-skill</h1>
  <p>面向华南理工大学与高校课程大作业的 AI 技能集合：把课程论文排版、答辩 PPT 制作与演示视频包装变成开箱即用的标准流程</p>
  <p>
    <img src="https://img.shields.io/badge/Skills-4_Included-CB2235?style=flat-square" alt="Skills Included" />
    <img src="https://img.shields.io/badge/Format-Agent_Skills-EC3D42?style=flat-square" alt="Agent Skills Format" />
    <img src="https://img.shields.io/badge/Style-SCUT_Academic-0070C0?style=flat-square" alt="SCUT Academic Style" />
    <img src="https://img.shields.io/badge/Platform-Windows-1B2234?style=flat-square" alt="Windows Platform" />
  </p>
</div>

---

## 为什么做

每到期末周或课程大作业截止前夜，很多同学都会遇到同一道坎：代码与实验好不容易跑通，距离提交只剩两天，手里却还压着两项耗时巨大的交付任务。

一方面，课程论文和设计报告要套用学院指定模板，既要保住封面校徽与评分表，又要调好宋体和 Times New Roman 混排、三级自动目录、三线表以及黑白打印依然清晰的结构图；稍有改动，页码和分页就全乱了。另一方面，课程演示视频通常有严格时长和文件体积限制，对着原始录屏从头剪辑停顿、套用统一风格的章节转场、配好清晰代码放大画面与软字幕，往往比写项目本身更耗费精力。

`awesome-schoolwork-skill` 把这些反复踩坑的交付经验沉淀为可直接安装的 AI Agent 技能。把你的代码仓、PPT、实验结果或原始录屏交给 AI，它就能按成熟规范一步步完成制作与核验，把时间还给真正重要的课程思考与工程实现。

---

## 做了什么

仓库目前收录四个核心技能（涵盖三大作业交付场景及新技能贡献工作流），后续将持续扩充更多高频课程任务：

| 技能模块 | 核心体验 | 你能得到什么 |
| :--- | :--- | :--- |
| **[write-class-report](skills/write-class-report/SKILL.md)** | 收集课程要求、模板、PPT 与代码提交记录，按规范撰写正文、绘制学术配图并自动排版 | 带官方封面与原生三级目录的 `.docx` 课程报告、三线表、300 DPI 黑白友好配图，以及逐页渲染核验的 PDF 版面预览 |
| **[make-course-defense-ppt](skills/make-course-defense-ppt/SKILL.md)** | 先对齐汇报目标与故事板，套用华工蓝白学术模板编写克制短句、匹配图表比例与平滑切换动画 | 目录与顶栏严格一致的 `.pptx` 答辩演示稿、带 `!!` 与 `creationId` 的垂直平滑动画，以及 PowerPoint 真机逐页导出核验图 |
| **[make-a-big-schoolwork-video](skills/make-a-big-schoolwork-video/SKILL.md)** | 自动扫描录屏与作业要求，先输出简洁剪辑稿由你确认，再以音频为主轴合成章节转场、命令条、源码窗口与字幕 | 符合时长与体积上限的 1080p MP4 成片、独立高清封面图、可开关软字幕与 `.srt` 文件，以及带点击书签的 MP4 章节 |
| **[write-scut-skill](skills/write-scut-skill/SKILL.md)** | 参照 `/learn` 提案先审后写流程，用完整不缩写命名与渐进式结构沉淀新技能，自动脱敏、校验并辅助提交 PR | 规范的 `SKILL.md` 与模块化子目录、内置 Step 6 本地/Issue 进化闭环，以及自动化的分支提交与 GitHub PR 创建流程 |

---

## 怎么做的

这套技能集合围绕实用、稳定、可核验三个原则来设计：

- **按需加载的模块化结构**：每个技能把主流程浓缩在 `SKILL.md`，把官方 Word 模板、视觉规范、排错手册和素材巡检脚本拆到独立子目录。AI 执行任务时按阶段读取对应资料，既保持响应轻量，又在遇到字体缺失、Word 目录刷新异常等具体问题时直接查表解决。
- **先对齐再执行，避免返工**：制作演示视频前，脚本先自动读取录屏分辨率、时长与工作区已有说明，只向你补充询问缺失约束，并生成一页即可扫完的剪辑稿；等你确认章节划分与删减停顿后，再进入完整渲染。
- **把肉眼抽查写进硬性验收流程**：写完报告后，系统先做自动化文本检查，再调用 Word 导出 PDF 并拼成多页缩略图逐页目视核查封面、目录页码与分页效果；做完答辩 PPT 后，先用脚本核对顶栏标签、标点克制度与 Morph 配对属性，再调用 PowerPoint COM 导出逐页 PNG 人工核查遮挡与溢出；剪辑视频时，在全片渲染前先输出关键帧拼图核对文字裁切与清晰度，成片后再通过 FFmpeg 完成音画时长对齐与全流无损解码校验。
- **华工风格开箱即用，外部模板同样适配**：内置脱敏后的本科生课程论文参考模板与华工蓝白学术演示风格，遇到其他学院或高校的专属模板和参考 PPT 时，也能自动提取配色、字体与版式进行适配。
- **越用越顺手的技能沉淀与回流机制**：每次交付后，如果你提出了新的排版偏好、排错经验或视频版式微调，AI 会先区分个人偏好与通用规则：确认后可将脱敏改动写入本地技能库，也可以直接生成结构化的 [GitHub Issue 改进单](.github/ISSUE_TEMPLATE/skill-improvement.yml) 反馈给上游仓库，方便维护者与 AI 快速审阅合并。

---

## 做的效果如何

每个技能都以可直接提交给任课教师的成品质量为交付标尺：

- **课程报告版面零散乱**：封面校徽与评分表完整收在第一页，目录页自动清除泄露页眉并对齐右端页码与点状引导线，正文从第 1 页重新编号，表格表头自动跨页重复且单行完整保留，全文用词正式易懂，兼顾非技术读者阅读体验。
- **答辩 PPT 简洁且动画稳**：每页只保留讲者提示所需的克制短句与核心数据图，实验图表按目标画框精确等比渲染并 1:1 对齐右侧色条，多页功能演示借助精确的 `!!` 命名与无阴影遮罩实现 PowerPoint 原生垂直平滑推进。
- **演示视频清晰且稳控体积**：全屏封面、目录与章节页直接覆盖口播过渡段，保持原语速自然流畅；代码讲解采用 1 比 1 原始像素裁切，保留源码锐利字迹；按目标体积上限留出安全余量自动换算码率，并确保音画时长误差小于 0.05 秒、全片解码零错误。
- **一套目录标准兼容主流工具**：仓库采用通用的 `skills` 多技能目录结构，既支持命令行一键安装，也方便直接拷贝到各类 AI 编程与文档助手中生效。

---

## 快速体验

### 方式一：命令行一键安装

如果本地已安装 Node.js，可以直接通过 `skills` 命令行安装整个集合，或按名称挑选单个技能：

```powershell
# 安装仓库内全部技能
npx skills add SCUTWiki/awesome-schoolwork-skill

# 按需安装单个技能
npx skills add SCUTWiki/awesome-schoolwork-skill --skill write-class-report
npx skills add SCUTWiki/awesome-schoolwork-skill --skill make-course-defense-ppt
npx skills add SCUTWiki/awesome-schoolwork-skill --skill make-a-big-schoolwork-video
npx skills add SCUTWiki/awesome-schoolwork-skill --skill write-scut-skill
```

### 方式二：手动克隆仓库

```powershell
git clone git@github.com:SCUTWiki/awesome-schoolwork-skill.git
```

将 `skills/` 下所需的技能目录复制到你所使用的 AI 助手技能目录中即可启用。

### 环境准备

- **使用 `write-class-report`**：推荐在 Windows 环境下安装 Microsoft Word 与 Python，并配备 `python-docx`、`python-pptx`、`matplotlib`、`Pillow`、`pypdfium2` 与 `pywin32`。
- **使用 `make-course-defense-ppt`**：推荐在 Windows 环境下安装 Microsoft PowerPoint 与 Python，并配备 `python-pptx` 与 `lxml`（如需精确渲染 SVG 实验图表可搭配 Playwright）。
- **使用 `make-a-big-schoolwork-video`**：需要安装 FFmpeg，并在 Python 环境中配备 `opencv-python`、`Pillow` 与 `numpy`。
- **使用 `write-scut-skill`**：推荐安装 Git 与 GitHub CLI（`gh`）并完成登录，以便 AI 自动完成分支推送与 PR 提交。

### 日常使用示例

在你的大作业项目目录下唤起技能，直接用自然语言说明需求：

- 撰写课程报告：`请用 $write-class-report，结合当前目录的代码、实验结果和答辩 PPT，帮我写一份课程设计报告。`
- 制作答辩 PPT：`请用 $make-course-defense-ppt，结合当前目录的项目文档、实验结果和界面截图，帮我做一份 8 分钟课程答辩 PPT。`
- 包装演示视频：`请用 $make-a-big-schoolwork-video，把当前目录的原始录屏包装成 5 分钟以内、体积控制在 50 MB 以内的大作业演示视频。`
- 沉淀并贡献新技能：`请用 $write-scut-skill，把我们刚才总结的课程实验画图流程沉淀成一个新技能，并自动提 PR 到仓库。`

### 仓库结构与文档入口

```text
awesome-schoolwork-skill/
├── assets/
│   └── logo.jpeg
└── skills/
    ├── write-class-report/
    │   ├── SKILL.md
    │   ├── resources/本科生课程论文参考模板.docx
    │   └── troubleshooting/
    ├── make-course-defense-ppt/
    │   ├── SKILL.md
    │   ├── references/
    │   └── scripts/
    ├── make-a-big-schoolwork-video/
    │   ├── SKILL.md
    │   ├── references/
    │   └── scripts/inspect_inputs.py
    └── write-scut-skill/
        └── SKILL.md
```

深入了解各技能的完整工作流与参考规范：

- 课程报告技能主文档：[skills/write-class-report/SKILL.md](skills/write-class-report/SKILL.md)
- 课程报告排错索引：[skills/write-class-report/troubleshooting/README.md](skills/write-class-report/troubleshooting/README.md)
- 答辩 PPT 技能主文档：[skills/make-course-defense-ppt/SKILL.md](skills/make-course-defense-ppt/SKILL.md)
- 答辩 PPT 视觉与文案规范：[skills/make-course-defense-ppt/references/style_guide.md](skills/make-course-defense-ppt/references/style_guide.md)
- 答辩 PPT 平滑与动画指南：[skills/make-course-defense-ppt/references/animations_and_morph.md](skills/make-course-defense-ppt/references/animations_and_morph.md)
- 演示视频技能主文档：[skills/make-a-big-schoolwork-video/SKILL.md](skills/make-a-big-schoolwork-video/SKILL.md)
- 视频制作与校验流水线：[skills/make-a-big-schoolwork-video/references/pipeline_spec.md](skills/make-a-big-schoolwork-video/references/pipeline_spec.md)
- 华工蓝白视觉风格指南：[skills/make-a-big-schoolwork-video/references/styles/scut-blue-white/style_guide.md](skills/make-a-big-schoolwork-video/references/styles/scut-blue-white/style_guide.md)
- 新技能编写与 PR 贡献指南：[skills/write-scut-skill/SKILL.md](skills/write-scut-skill/SKILL.md)

---

## 团队与共建

<table>
  <tr>
    <td align="center" width="180">
      <a href="https://github.com/tianma-afk">
        <img src="https://avatars.githubusercontent.com/u/183824852?v=4" width="68" alt="Xiangbo Sun" /><br />
        <b>Xiangbo Sun</b>
      </a><br />
      <a href="https://github.com/tianma-afk">@tianma-afk</a><br />
      <sub>仓库发起与核心技能设计维护</sub>
    </td>
  </tr>
</table>

欢迎华南理工及各高校同学参与共建，让每个人的期末交付都更轻松高效：

- **日常规则微调 / 踩坑排错反馈**：使用 [Skill 改进建议模板](.github/ISSUE_TEMPLATE/skill-improvement.yml) 提交脱敏后的 GitHub Issue（AI 可直接生成规范草稿与预填链接），便于维护者用 AI 汇总评估并合入主仓。
- **新增完整技能 / 学院模板 / 风格包**：欢迎直接提交 Pull Request，贡献脱敏后的新大作业技能、学院 `.docx` 模板或 `references/styles/` 视觉风格包。
