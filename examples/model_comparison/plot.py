import argparse
import csv
from pathlib import Path

from matplotlib import pyplot as plt
from matplotlib.transforms import ScaledTranslation


DATA = Path(__file__).with_name("results.csv")
FIGURE_SIZE = (6.2, 4.0)
PNG_DPI = 300
LEGEND_GAP_PT = 7.5
INK = "#1F2933"
MODELS = (
    ("model_a", "Model A", "#3B608E", "s", "--"),
    ("model_b", "Model B", "#A73730", "D", "-."),
)
STYLE = {
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.labelsize": 9,
    "text.color": INK,
    "axes.labelcolor": INK,
    "axes.edgecolor": "#8C96A0",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.color": "#52606D",
    "ytick.color": "#52606D",
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "axes.axisbelow": True,
    "pdf.fonttype": 42,
}


def draw_figure():
    with DATA.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    years = [int(row["year"]) for row in rows]
    observed = [float(row["observed"]) for row in rows]

    with plt.rc_context(STYLE):
        fig, (levels, errors) = plt.subplots(
            2, 1, sharex=True, figsize=FIGURE_SIZE, height_ratios=[1.4, 1]
        )
        fig.subplots_adjust(left=0.14, right=0.98, bottom=0.13, top=0.88, hspace=0.30)

        levels.plot(years, observed, color=INK, marker="o", markersize=4,
                    linewidth=1.7, zorder=3, label="Observed")
        bars = []
        width = 0.32
        for index, (column, label, color, marker, linestyle) in enumerate(MODELS):
            predicted = [float(row[column]) for row in rows]
            levels.plot(years, predicted, color=color, marker=marker, markersize=3.5,
                        linewidth=1.5, linestyle=linestyle, label=label)
            x = [year + (index - 0.5) * (width + 0.06) for year in years]
            residuals = [prediction - measurement for prediction, measurement
                         in zip(predicted, observed)]
            bars.extend(errors.bar(x, residuals, width=width, color=color))

        gap = ScaledTranslation(0, LEGEND_GAP_PT / 72, fig.dpi_scale_trans)
        levels.legend(loc="lower left", bbox_to_anchor=(0, 1),
                      bbox_transform=levels.transAxes + gap, ncols=3,
                      borderaxespad=0, borderpad=0, frameon=False, handlelength=2.6)
        levels.set(ylabel="Yield (t/ha)", ylim=(3.8, 6.0), yticks=[4.0, 4.5, 5.0, 5.5, 6.0])
        errors.set(xlabel="Year", ylabel="Residual (t/ha)", xticks=years,
                   ylim=(-0.94, 0.94), yticks=[-0.8, -0.4, 0, 0.4, 0.8])
        errors.axhline(0, color="#8C96A0", linewidth=0.8, zorder=3)

        for bar in (min(bars, key=lambda patch: patch.get_height()),
                    max(bars, key=lambda patch: patch.get_height())):
            value = bar.get_height()
            if value < 0:
                x, offset, horizontal, vertical = bar.get_x(), (-4, 1), "right", "center"
            else:
                x = bar.get_x() + bar.get_width() / 2
                offset, horizontal, vertical = (0, 3), "center", "bottom"
            errors.annotate(
                f"{value:+.2f}".replace("-", "−"), (x, value), xytext=offset,
                textcoords="offset points", ha=horizontal, va=vertical, fontsize=8,
            )

        for ax, panel in zip((levels, errors), ("(a)", "(b)")):
            ax.grid(axis="y", color="#E6EAF0", linewidth=0.5)
            ax.tick_params(length=3, width=0.65)
            ax.text(0.02, 0.96, panel, transform=ax.transAxes, va="top",
                    fontweight="bold", fontsize=10.5)
        fig.align_ylabels()
    return fig


def main():
    parser = argparse.ArgumentParser(description="Render the synthetic yield comparison.")
    parser.add_argument("--output-dir", type=Path, default=Path("dist/example"))
    output_dir = parser.parse_args().output_dir
    output_dir.mkdir(parents=True, exist_ok=True)

    fig = draw_figure()
    with plt.rc_context(STYLE):
        fig.savefig(output_dir / "model-comparison.png", dpi=PNG_DPI)
        fig.savefig(output_dir / "model-comparison.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
