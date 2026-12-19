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


def through_the_wall(results: dict):
    """von Mises stress and Spindler's factor against depth below the outer surface, with and
    without the layer: the whole wall on the left, the outer part on the right."""
    wall = results["through_the_wall"]
    depth = np.array(wall["depth_below_surface"])
    carburised = wall["carburised_depth"]
    zoom = 4.0 * carburised
    fig, axes = _figure(0.62, 2, 2, sharey="row")
    panels = (
        ("equivalent", "von Mises stress over\nsurface, no layer"),
        ("factor", "Ductility factor"),
    )
    for row, (key, label) in enumerate(panels):
        for column, limit in enumerate((depth.max(), zoom)):
            axis = axes[row, column]
            shown = depth <= limit
            axis.axvline(carburised, **REFERENCE, label="carburised depth")
            axis.plot(
                depth[shown],
                np.array(wall["plain"][key])[shown],
                color=CONTEXT,
                linewidth=1.6,
                label="no layer",
            )
            axis.plot(
                depth[shown],
                np.array(wall["layer"][key])[shown],
                color=ACCENT,
                linewidth=1.6,
                label="with layer",
            )
            axis.set_xlim(0.0, limit)
            if column == 0:
                axis.set_ylabel(label)
            if row == 1:
                axis.set_xlabel("Depth below the outer surface (mm)")
    axes[0, 0].set_title("Whole wall", fontsize="medium", loc="left")
    axes[0, 1].set_title("Outer part", fontsize="medium", loc="left")
    axes[0, 0].legend(frameon=False, loc="upper right", fontsize="small")
    fig.tight_layout()
    fig.subplots_adjust(wspace=0.14)
    return fig
