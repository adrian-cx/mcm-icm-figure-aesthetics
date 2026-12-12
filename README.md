# MCM/ICM Figure Aesthetics

[简体中文](README.zh-CN.md) · [Releases](https://github.com/adrian-cx/mcm-icm-figure-aesthetics/releases) · [Changelog](CHANGELOG.md)

An agent skill for designing, revising, and reviewing research figures for MCM/ICM papers and other technical reports. Give the agent a claim, data or a draft figure, and a target print width. The skill helps it choose a figure type, build the graphic with editable tools, and review the exported result at the size readers will see.

## What it helps you make

| Figure task | How the skill helps |
| --- | --- |
| Compare models, treatments, or scenarios | Align forest plots, conditional distributions, and paired comparisons. Keep scales, units, and uncertainty legible. |
| Combine time series, rankings, and multiple evidence tracks | Link panels by observation ID, align annotation tracks by row and column keys, and preserve space for missing observations. |
| Explain spatial and spatiotemporal results | Match maps to local views, pair 3D voxels with dated slices, and trace events back to their source cells. |
| Draw a method or mechanism | Route workflows and feedback loops in SVG, use TikZ for math-heavy diagrams, or combine a Python data layer with vector annotation. |
| Prepare a figure for submission | Check typography, color, arrows, and legends at print size. Prepare vector output, a preview, an English caption, and a LaTeX insertion snippet when requested. |

## Install in Codex

For a user-wide install on macOS or Linux, clone the `v1.0.0` release into your skill directory.

```sh
mkdir -p "$HOME/.agents/skills"
git clone --branch v1.0.0 --single-branch \
  https://github.com/adrian-cx/mcm-icm-figure-aesthetics.git \
  "$HOME/.agents/skills/mcm-icm-figure-aesthetics"
```

For a project-only install, extract the release’s skill archive into the project's `.agents/skills/` directory. The resulting path should be `.agents/skills/mcm-icm-figure-aesthetics/SKILL.md`. Open a new Codex session if the skill does not appear. [Codex skill locations and invocation](https://learn.chatgpt.com/docs/build-skills)

The skill is instruction-based. Rendering tools such as Matplotlib, an SVG renderer, or LaTeX are used according to the task and the available environment. The skill instructions and references are written in Chinese. Prompts in either English or Chinese can invoke it.

## Try it

```text
Use $mcm-icm-figure-aesthetics to turn results.csv into a figure for
my MCM paper. Compare observations with two models, and show signed
residuals in a second panel. The final width is 6.2 inches. Keep the
units and zero reference visible. Return an editable source file,
a vector PDF, and an English caption.
```

For a figure review, attach the source figure or PDF and give the final placement width. Ask for specific fixes and a second review of the exported PDF.

## Read the skill

| File | What it contains |
| --- | --- |
| [SKILL.md](SKILL.md) | Figure selection, composition, tool routing, and a final review checklist |
| [Composition and micro-craft](references/01-aesthetic-taste-bible.md) | Grids, panel hierarchy, inset connectors, label routing, and typography at print size |
| [Color and typography](references/02-color-and-typography.md) | Seven palettes, fill and stroke opacity, contrast, and physical sizing |
| [Tool recipes](references/03-tool-routing-recipes.md) | Matplotlib, HTML/SVG, TikZ, and mixed vector workflows |
| [Figure exemplars](references/04-o-award-exemplars.md) | Transferable patterns from MCM/ICM Outstanding papers and two reference-image studies |

The exemplar notes retain original figure identifiers and explain how to reproduce the patterns with your own data and assets.

## Versions

`main` is the development branch. Tagged releases use `vMAJOR.MINOR.PATCH` and ship an installable skill archive. Corrections use a patch release, compatible additions use a minor release, and breaking changes to installation or invocation use a major release. For each release, update `metadata.version` in `SKILL.md` and record the changes in the changelog before tagging the release commit. [Release history](CHANGELOG.md)

To update a Git install, run `git fetch --tags` in the installed skill directory and switch to the desired release with `git switch --detach <release-tag>`.
