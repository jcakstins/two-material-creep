"""The paper's figures. Each takes the paper's facts and returns a matplotlib figure in the
look of the papers' kit.

One style throughout the series: the series the text is about takes the accent colour, what it
is compared with steps back to grey, and reference lines are thin, dashed and grey.
"""

from __future__ import annotations

from functools import partial
from operator import mul, truediv

import numpy as np
import tabard as tb

from facts import Facts
from sources import KIT

ACCENT = "#1F5FB8"
ACCENT_LIGHT = "#C9DAF2"
CONTEXT = "#8E97A6"
MUTED = "#3F4650"
BAND = "#E6E9EE"

# The strain ranges drawn, in bulk yield strains, with the colour of each.
SHOWN = ((3.0, ACCENT), (4.0, MUTED), (6.0, CONTEXT))


def _over(scale: float, value):
    return truediv(value, scale)


def _figure(height: float, columns: int = 1):
    """A figure as wide as the text and `height` times as tall."""
    fig, _ = tb.chart(brand=KIT)
    width = fig.get_size_inches()[0]
    fig.clf()
    fig.set_size_inches(width, width * height)
    return fig, fig.subplots(1, columns)


def cycle(f: Facts, height: float = 0.44):
    """Left: the steady start-of-dwell stress of a slice against its yield stress, for three
    strain ranges. Right: its creep strain per cycle over the bulk's."""
    fig, (left, right) = _figure(height, 2)
    study = f.results["cycle"]
    yields, few = np.array(study["yields"]), np.array(study["solver_yields"])
    hardening = f.results["hardening"]
    for strain_range, colour in SHOWN:
        row = f.cycle_row(strain_range)
        left.plot(yields, row["steady_start"], color=colour, linewidth=2.0)
        left.plot(
            few,
            row["solver_start"],
            "o",
            color=colour,
            markersize=4.5,
            markeredgecolor="white",
            clip_on=False,
        )
        ratio = np.array(row["steady_creep_over_bulk"]["0.7"])
        right.plot(yields, np.maximum(ratio, 1e-4), color=colour, linewidth=2.0)
        solver = np.maximum(np.array(row["solver_creep_over_bulk"]), 1e-4)
        right.plot(
            few, solver, "o", color=colour, markersize=4.5, markeredgecolor="white", clip_on=False
        )
        peak = min(strain_range / 2, 2.9)
        left.text(peak - 0.1, peak + 0.2, f"range {strain_range:.0f}", color=colour, ha="right")
        for other in hardening["rows"]:
            if other["strain_range"] == strain_range:
                left.plot(
                    hardening["yields"],
                    other["start"],
                    "s",
                    markerfacecolor="none",
                    markeredgecolor=colour,
                    markersize=5.5,
                    clip_on=False,
                )
    left.set_xlabel("Yield stress of the slice")
    left.set_ylabel("Steady start-of-dwell stress")
    left.set_xlim(1.0, 3.0)
    left.set_ylim(0.0, 3.4)
    right.axhline(1.0, color=CONTEXT, linewidth=0.8, linestyle="--")
    right.text(1.05, 0.75, "the bulk", color=MUTED, ha="left", va="top")
    right.set_yscale("log")
    right.set_ylim(1e-4, 20.0)
    right.set_xlim(1.0, 3.0)
    right.set_xlabel("Yield stress of the slice")
    right.set_ylabel("Creep strain per cycle over the bulk's")
    return fig


def regions(f: Facts, height: float = 0.5):
    """The plane of strain range and slice yield stress: where the steady cycle of a slice has
    less creep strain than the bulk for every dwell length, where it has more, and between
    them the line of equal creep strain for two dwell lengths."""
    fig, ax = _figure(height)
    grid = f.results["map"]
    ranges, yields = np.array(grid["ranges"]), np.array(grid["yields"])
    # The two regions are closed forms, drawn on a finer grid than the stored one.
    fine_range, fine_yield = np.meshgrid(
        np.linspace(ranges[0], ranges[-1], 1200), np.linspace(1.0, 3.0, 800), indexing="ij"
    )
    start = np.maximum(0.0, np.minimum(fine_yield, fine_range - fine_yield))
    bulk = np.minimum(1.0, fine_range - 1.0)
    strength = 1 + (f.strength_ratio - 1) * (fine_yield - 1) / (f.surface_yield - 1)
    behind = (start <= bulk).astype(float)
    ahead = (start >= strength * bulk).astype(float)
    ax.contourf(fine_range, fine_yield, behind, levels=[0.5, 1.5], colors=[BAND])
    ax.contourf(fine_range, fine_yield, ahead, levels=[0.5, 1.5], colors=[ACCENT_LIGHT])
    strain_range, hardness = np.meshgrid(ranges, yields[1:], indexing="ij")
    for relaxed, style in (("0.9", ":"), ("0.7", "--")):
        ratio = np.array(grid["creep_over_bulk"][relaxed])[:, 1:]  # the first slice is the bulk
        ax.contour(
            strain_range,
            hardness,
            ratio,
            levels=[1.0],
            colors=[MUTED],
            linewidths=1.0,
            linestyles=style,
        )
    ax.plot(ranges, ranges / 2, color=ACCENT, linewidth=1.2)
    ax.axhline(f.surface_yield, color=CONTEXT, linewidth=0.8, linestyle="--")
    ax.text(1.3, f.surface_yield + 0.03, "surface of the layer", color=MUTED, va="bottom")
    ax.text(
        2.3,
        2.1,
        "less creep strain than the bulk\nfor every dwell length",
        color=MUTED,
        ha="center",
    )
    ax.text(5.9, 1.3, "more than the bulk\nfor every dwell length", color=ACCENT, ha="center")
    ax.text(5.05, 2.35, "slice with the highest\nstart-of-dwell stress", color=ACCENT, va="top")
    ax.set_xlim(ranges[0], ranges[-1])
    ax.set_ylim(1.0, 3.0)
    ax.set_xlabel("Strain range in bulk yield strains")
    ax.set_ylabel("Yield stress of the slice over the bulk's")
    scale = 100 * f.yield_strain()
    # The figure is copied by pickling, so the two scale functions cannot be lambdas.
    top = ax.secondary_xaxis("top", functions=(partial(mul, scale), partial(_over, scale)))
    top.set_xlabel("Total strain range for the cast of the tests (%)")
    return fig
