# 美赛与科研图件审美 Skill

[English](README.md) · [最新版本](https://github.com/adrian-cx/mcm-icm-figure-aesthetics/releases/latest) · [更新日志](CHANGELOG.md)

面向 MCM/ICM 美赛论文和科研报告的 Agent Skill，可用于选图、绘制、精修和审片。提供要表达的结论、原始数据或图稿，以及论文中的实际嵌入宽度。Skill 会指导 Agent 选择图型和绘图工具、保留可编辑源文件，并按读者看到的实寸检查终导结果。

## 适用场景

| 任务 | Skill 如何处理 |
| --- | --- |
| 比较模型、处理组或情景 | 对齐森林图、条件分布和配对比较，保留单位、基准和区间定义。 |
| 组合时序、排名与多轨证据 | 用观测 ID 对应不同面板，按行列键对齐注释轨，并为缺测保留原位置。 |
| 表达空间及时空结果 | 对应地图与局部窗，用日期切片补足体素图读数，从轨迹回查事件的原始格点。 |
| 绘制方法框架与机理 | 用 SVG 整理流程与反馈，以 TikZ 排数学符号，或把 Python 数据层与矢量标注合成。 |
| 准备投稿或提交美赛论文 | 按实寸核字、配色、连线与图例，默认交付 PNG 与矢量图，提供英文图注和 LaTeX 插图代码。 |

## 安装到 Codex

从最新版下载名为 `mcm-icm-figure-aesthetics-v*.zip` 的附件。将其中的 `mcm-icm-figure-aesthetics` 目录解压到个人目录 `~/.agents/skills/`，或项目根目录下的 `.agents/skills/`。解压后的目录中应同时有 `SKILL.md` 与 `references/`。 [最新版本](https://github.com/adrian-cx/mcm-icm-figure-aesthetics/releases/latest) · [Codex Skill 安装位置](https://learn.chatgpt.com/docs/build-skills)

macOS 或 Linux 用户也可以用 Git 安装，将 `tag` 替换为要安装的版本标签。

```sh
tag='<版本标签>'
mkdir -p "$HOME/.agents/skills"
git clone --branch "$tag" --single-branch \
  https://github.com/adrian-cx/mcm-icm-figure-aesthetics.git \
  "$HOME/.agents/skills/mcm-icm-figure-aesthetics"
```

若列表尚未出现该 Skill，可新开 Codex 会话。更新已有 Git 安装时，在安装目录运行 `git fetch --tags`，再用 `git switch --detach <版本标签>` 切换版本。

本 Skill 以指令和参考文档为主。实际绘图按任务和环境调用 Matplotlib、SVG 渲染器或 LaTeX 等工具。指令和参考正文为中文，可用中英文提示调用。

## 试用

用仓库自带的[合成产量数据](examples/model_comparison/results.csv)试跑。

```text
用 $mcm-icm-figure-aesthetics 绘制 examples/model_comparison/results.csv。
上图对比观测产量与两个模型，下图显示预测值减观测值的有符号残差，
两图共用年份轴。论文嵌入宽度为 6.2 英寸。请交付可编辑源、同名 PNG 和
矢量 PDF，以及英文图注。
```

![合成产量及两个模型的有符号残差双面板图](examples/model_comparison/model-comparison.png)

残差图每年左侧为 Model A，右侧为 Model B。图中标出了 Model A 在 2021 年的残差 −0.70 t/ha，以及 Model B 在 2022 年的残差 +0.40 t/ha。

在仓库根目录运行[示例脚本](examples/model_comparison/plot.py)，PNG 和 PDF 会生成在 `dist/example/`。

```sh
python3 -m pip install -r examples/model_comparison/requirements.txt
python3 examples/model_comparison/plot.py
```

审片时，附上原图或论文 PDF，并给出最终嵌入宽度。可要求修改源文件，再复查导出的 PDF。

## 投稿体积与实寸间距

将 20 MB 作为整篇 PDF 的压缩目标。COMAP 2027 年要求提交的 PDF 小于 25 MB，提交前按对应赛年的官方规则核对。 [COMAP 官方规则](https://www.contest.comap.com/undergraduate/contests/mcm/instructions.php)

跨格式验收时，间距中的 `px` 按最终版面上的 CSS 像素理解。图例的 `8–10 CSS px` 对应 PDF 实寸 `6–7.5 pt`，`16 CSS px` 对应 `12 pt`。上面的示例统一用 `7.5 pt` 图例净距。 [W3C 长度单位](https://www.w3.org/TR/css-values-4/#absolute-lengths)

## 文档导航

| 文件 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | 图型选择、构图、工具路线与终导审片清单 |
| [构图与微工艺](references/01-aesthetic-taste-bible.md) | 网格、面板层级、局部窗锚线、外标走线与实寸排版 |
| [色彩与排版](references/02-color-and-typography.md) | 七套色板、透明度、对比度与纸面尺寸换算 |
| [工具配方](references/03-tool-routing-recipes.md) | Matplotlib、HTML/SVG、TikZ 与混合矢量管线 |
| [图件标杆](references/04-o-award-exemplars.md) | 美赛 O 奖论文和两批参考图中可复用的构图与实现方法 |

标杆页保留原论文编号与图号。P1／P2 文件名用于标识参考图集。上方试用图附有可直接运行的数据和代码。

## 版本维护

在 `main` 分支持续维护。查阅已安装的发行版本时，以 `vMAJOR.MINOR.PATCH` Git 标签或 ZIP 文件名为准。Frontmatter 随 Skill 原文打包。 [更新日志](CHANGELOG.md) · [发布清单](RELEASING.md)
