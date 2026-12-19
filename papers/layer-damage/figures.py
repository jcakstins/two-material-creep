"""The paper's figure. It takes results.json as loaded and returns a matplotlib figure in the
look of the papers' kit: the series the text is about in the accent colour, what it is
compared with in grey, reference lines thin, dashed and grey.
"""

from __future__ import annotations

import numpy as np
import tabard as tb

from sources import KIT

ACCENT = "#1F5FB8"
CONTEXT = "#8E97A6"
MUTED = "#3F4650"
REFERENCE = dict(color=MUTED, linewidth=0.9, linestyle=(0, (5, 3)))


def _figure(height: float, rows: int = 1, columns: int = 1, **subplots):
    """A figure as wide as the text and `height` times as tall, with a grid of axes."""
    fig, _ = tb.chart(brand=KIT)
    width = fig.get_size_inches()[0]
    fig.clf()
    fig.set_size_inches(width, width * height)
    return fig, fig.subplots(rows, columns, **subplots)


def cracking(results: dict):
    """Depth of cracking as a fraction of the carburised depth against creep strain, one
    panel for each cast and treatment on one scale: the mean depth with its scatter, the
    deepest crack and the fitted line."""
    rows = results["cracking_against_strain"]["rows"]
    fig, axes = _figure(0.72, 2, 2, sharex=True, sharey=True)
    for index, (axis, row) in enumerate(zip(axes.flat, rows, strict=True)):
        depth = row["carburised_depth"]
        strain = np.array([t["creep_strain"] for t in row["tests"]])
        mean = np.array([t["mean_crack"] for t in row["tests"]]) / depth
        scatter = np.array([t["crack_scatter"] for t in row["tests"]]) / depth
        deepest = np.array([t["deepest_crack"] for t in row["tests"]]) / depth
        axis.axhline(1.0, **REFERENCE, label="carburised depth")
        axis.plot(
            strain, deepest, "o", color=CONTEXT, markersize=4.5, label="deepest crack", zorder=2
        )
        line = np.array([0.0, 1.7])
        axis.plot(
            line,
            (line - row["strain_at_surface"]) / row["strain_per_depth"] / depth,
            color=ACCENT,
            linewidth=1.0,
            zorder=3,
        )
        axis.errorbar(
            strain,
            mean,
            yerr=scatter,
            fmt="o",
            color=ACCENT,
            markersize=6,
            markeredgecolor="white",
            markeredgewidth=1.0,
            elinewidth=1.0,
            capsize=0,
            label="mean crack depth",
            zorder=4,
        )
        axis.set_title(
            f"{row['condition']} ({1000.0 * depth:.0f} µm)", fontsize="medium", loc="left"
        )
        axis.set_xlim(0.0, 1.7)
        axis.set_ylim(0.0, 4.4)
        if index >= 2:
            axis.set_xlabel("Creep strain at interruption (%)")
        if index % 2 == 0:
            axis.set_ylabel("Crack depth /\ncarburised depth")
    axes.flat[0].legend(frameon=False, loc="upper left", fontsize="small")
    fig.tight_layout()
    return fig
