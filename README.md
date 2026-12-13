# MCM/ICM Figure Aesthetics

[简体中文](README.zh-CN.md) · [Latest release](https://github.com/adrian-cx/mcm-icm-figure-aesthetics/releases/latest) · [Changelog](CHANGELOG.md)

An agent skill for designing, revising, and reviewing research figures for MCM/ICM papers and other technical reports. Give the agent a claim, data or a draft figure, and a target print width. The skill helps it choose a figure type, build the graphic with editable tools, and review the exported result at the size readers will see.

## What it helps you make

| Figure task | How the skill helps |
| --- | --- |
| Compare models, treatments, or scenarios | Align forest plots, conditional distributions, and paired comparisons. Keep scales, units, and uncertainty legible. |
| Combine time series, rankings, and multiple evidence tracks | Link panels by observation ID, align annotation tracks by row and column keys, and preserve space for missing observations. |
| Explain spatial and spatiotemporal results | Match maps to local views, pair 3D voxels with dated slices, and trace events back to their source cells. |
| Draw a method or mechanism | Route workflows and feedback loops in SVG, use TikZ for math-heavy diagrams, or combine a Python data layer with vector annotation. |
| Prepare a figure for submission | Review typography, color, arrows, and legends at print size. Export PNG and vector files by default, with an English caption and LaTeX insertion code. |

## Install in Codex

Download the named `mcm-icm-figure-aesthetics-v*.zip` asset from the latest release. Extract its `mcm-icm-figure-aesthetics` folder into `~/.agents/skills/` for personal use, or into `.agents/skills/` at the project root for project-only use. The folder should contain `SKILL.md` alongside `references/`. [Latest release](https://github.com/adrian-cx/mcm-icm-figure-aesthetics/releases/latest) · [Codex skill locations](https://learn.chatgpt.com/docs/build-skills)

For a Git installation on macOS or Linux, set `tag` to the release tag you want to install.

```sh
tag='<release-tag>'
mkdir -p "$HOME/.agents/skills"
git clone --branch "$tag" --single-branch \
  https://github.com/adrian-cx/mcm-icm-figure-aesthetics.git \
  "$HOME/.agents/skills/mcm-icm-figure-aesthetics"
```

Open a fresh Codex session if the skill does not appear. To update an existing Git installation, run `git fetch --tags` in the installed directory, then `git switch --detach <release-tag>`.

The skill is instruction-based. Rendering tools such as Matplotlib, an SVG renderer, or LaTeX are used according to the task and the available environment. The skill instructions and references are written in Chinese. Prompts in either English or Chinese can invoke it.

## Try it

Use the [synthetic yield data](examples/model_comparison/results.csv) to try the skill.

```text
Use $mcm-icm-figure-aesthetics to plot examples/model_comparison/results.csv.
Compare observed yield with both models above, and show prediction minus
observation below. Share the year axis across panels. Use a 6.2-inch width
and return the editable source, matching PNG and PDF, and an English caption.
```

![Two-panel plot of synthetic yields and signed model residuals](examples/model_comparison/model-comparison.png)

The lower panel places Model A on the left of each year and Model B on the right. Its labels mark Model A's −0.70 t/ha residual in 2021 and Model B's +0.40 t/ha residual in 2022.

Run the [example script](examples/model_comparison/plot.py) from the repository root to generate the PNG and PDF in `dist/example/`.

```sh
python3 -m pip install -r examples/model_comparison/requirements.txt
python3 examples/model_comparison/plot.py
```

For a figure review, attach the source figure or PDF and give the final placement width. Ask for specific fixes and a second review of the exported PDF.

## Submission and print measurements

Use 20 MB as a working PDF size target. COMAP's 2027 rules require the submitted PDF to be under 25 MB. Check the rule for the contest year before submitting. [COMAP rules](https://www.contest.comap.com/undergraduate/contests/mcm/instructions.php)

For cross-format spacing checks, read the guidance's `px` values as CSS pixels at the final placement width. A legend gap of 8–10 CSS px is 6–7.5 pt in the placed PDF, and 16 CSS px is 12 pt. The sample figure uses a 7.5 pt legend gap in both the PNG and PDF. [W3C length units](https://www.w3.org/TR/css-values-4/#absolute-lengths)

## Read the skill

| File | What it contains |
| --- | --- |
| [SKILL.md](SKILL.md) | Figure selection, composition, tool routing, and a final review checklist |
| [Composition and micro-craft](references/01-aesthetic-taste-bible.md) | Grids, panel hierarchy, inset connectors, label routing, and typography at print size |
| [Color and typography](references/02-color-and-typography.md) | Seven palettes, fill and stroke opacity, contrast, and physical sizing |
| [Tool recipes](references/03-tool-routing-recipes.md) | Matplotlib, HTML/SVG, TikZ, and mixed vector workflows |
| [Figure exemplars](references/04-o-award-exemplars.md) | Transferable patterns from MCM/ICM Outstanding papers and two reference-image studies |

The exemplar notes retain original paper and figure identifiers. The P1/P2 filenames identify the reference collections. The sample above ships with its own data and rendering code.

## Versions

`main` is the development branch. Use the `vMAJOR.MINOR.PATCH` tag or ZIP filename to identify the installed release. Skill frontmatter ships as part of the packaged content. [Changelog](CHANGELOG.md) · [Release checklist](RELEASING.md)
