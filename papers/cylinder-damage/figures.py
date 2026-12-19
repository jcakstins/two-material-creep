"""The paper's figure. It takes results.json as loaded and returns a matplotlib figure in the
look of the papers' kit: the series the text is about in the accent colour, what it is
compared with in grey, reference lines thin, dashed and grey.
"""

from __future__ import annotations

import numpy as np
import tabard as tb

from sources import KIT

ACCENT = "#1F5FB8"
SECOND = "#0F2C59"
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


def through_the_wall(results: dict):
    """von Mises stress in the outer part of the wall as a ratio to the tube without a layer
    at the same depth: the graded layer and its equivalent uniform layer."""
    wall = results["through_the_wall"]
    depth = np.array(wall["depth_over_carburised"])
    shown = depth <= wall["depths_shown"]
    fig, axis = _figure(0.42)
    axis.axhline(1.0, color=CONTEXT, linewidth=1.6, label="no layer")
    axis.axvline(1.0, **REFERENCE, label="carburised depth")
    for case, colour, label in (
        ("uniform", SECOND, "uniform layer"),
        ("graded", ACCENT, "graded layer"),
    ):
        axis.plot(
            depth[shown],
            np.array(wall["stress_over_plain"][case])[shown],
            color=colour,
            linewidth=1.7,
            label=label,
        )
    axis.set_xlim(0.0, wall["depths_shown"])
    axis.set_ylim(0.0, 2.4)
    axis.set_xlabel("Depth below the outer surface / carburised depth")
    axis.set_ylabel("von Mises stress /\nthat without a layer")
    handles, labels = axis.get_legend_handles_labels()
    order = [labels.index(name) for name in ("graded layer", "uniform layer", "no layer")]
    order.append(labels.index("carburised depth"))
    axis.legend(
        [handles[i] for i in order], [labels[i] for i in order], frameon=False, loc="upper right"
    )
    fig.tight_layout()
    return fig
