# 美赛与科研图件审美 Skill

[English](README.md) · [版本发布](https://github.com/adrian-cx/mcm-icm-figure-aesthetics/releases) · [更新日志](CHANGELOG.md)

面向 MCM/ICM 美赛论文和科研报告的 Agent Skill，可用于选图、绘制、精修和审片。提供要表达的结论、原始数据或图稿，以及论文中的实际嵌入宽度。Skill 会指导 Agent 选择图型和绘图工具、保留可编辑源文件，并按读者看到的实寸检查终导结果。

## 适用场景

| 任务 | Skill 如何处理 |
| --- | --- |
| 比较模型、处理组或情景 | 对齐森林图、条件分布和配对比较，保留单位、基准和区间定义。 |
| 组合时序、排名与多轨证据 | 用观测 ID 对应不同面板，按行列键对齐注释轨，并为缺测保留原位置。 |
| 表达空间及时空结果 | 对应地图与局部窗，用日期切片补足体素图读数，从轨迹回查事件的原始格点。 |
| 绘制方法框架与机理 | 用 SVG 整理流程与反馈，以 TikZ 排数学符号，或把 Python 数据层与矢量标注合成。 |
| 准备投稿或提交美赛论文 | 按实寸核字、配色、连线与图例，按需交付矢量图、预览、英文图注和 LaTeX 插图代码。 |

## 安装到 Codex

macOS 或 Linux 用户可将 `v1.0.0` 装入个人 Skill 目录，在不同项目中调用。

```sh
mkdir -p "$HOME/.agents/skills"
git clone --branch v1.0.0 --single-branch \
  https://github.com/adrian-cx/mcm-icm-figure-aesthetics.git \
  "$HOME/.agents/skills/mcm-icm-figure-aesthetics"
```

若只在一个项目使用，将发布页的 Skill 压缩包解压到项目的 `.agents/skills/` 目录。安装后应能看到 `.agents/skills/mcm-icm-figure-aesthetics/SKILL.md`。若列表尚未出现该 Skill，可重新打开 Codex 会话。 [Codex Skill 安装位置和调用方式](https://learn.chatgpt.com/docs/build-skills)

本 Skill 以指令和参考文档为主。实际绘图按任务和环境调用 Matplotlib、SVG 渲染器或 LaTeX 等工具。指令和参考正文为中文，可用中英文提示调用。

## 试用

```text
用 $mcm-icm-figure-aesthetics 把 results.csv 做成我的美赛论文图。
左图比较观测值和两个模型，右图给出有符号残差。论文嵌入宽度为
6.2 英寸，单位和零基准都要可读。请交付可编辑源文件、矢量 PDF 和英文图注。
```

审片时，附上原图或论文 PDF，并给出最终嵌入宽度。可要求修改源文件，再复查导出的 PDF。

## 文档导航

| 文件 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | 图型选择、构图、工具路线与终导审片清单 |
| [构图与微工艺](references/01-aesthetic-taste-bible.md) | 网格、面板层级、局部窗锚线、外标走线与实寸排版 |
| [色彩与排版](references/02-color-and-typography.md) | 七套色板、透明度、对比度与纸面尺寸换算 |
| [工具配方](references/03-tool-routing-recipes.md) | Matplotlib、HTML/SVG、TikZ 与混合矢量管线 |
| [图件标杆](references/04-o-award-exemplars.md) | 美赛 O 奖论文和两批参考图中可复用的构图与实现方法 |

标杆页保留原始图号和文件名，并说明如何用自己的数据和素材重建相应图型。

## 版本维护

在 `main` 分支持续更新，以 `vMAJOR.MINOR.PATCH` 标签发布可安装的 Skill 压缩包。修订文字或修复问题升补丁版本，兼容地增加图型和配方升次版本，安装或调用方式出现破坏性变更时升主版本。发布前在 `SKILL.md` 中更新 `metadata.version`，同步更新日志，再为发布提交打标签。 [版本记录](CHANGELOG.md)

通过 Git 安装后，可在 Skill 目录运行 `git fetch --tags`，再用 `git switch --detach <版本标签>` 切换到需要的版本。
