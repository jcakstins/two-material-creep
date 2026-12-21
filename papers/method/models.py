"""The model of each paper as a schematic: what the model is, and what the paper asks of it.

Part (a) of each figure is a drawing. Part (b) is a sketch that shows the kind of behaviour
the paper is about. It has no measured or stored numbers in it, and each caption says so.
The schematic of Part V, which has a computed panel, is in slices.py.
"""

from __future__ import annotations

import numpy as np
import tabard as tb
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle
from slices import ACCENT, BULK, CONTEXT, LAYER, MUTED


def _canvas(brand, height: float, widths=(1.0, 1.0)):
    """A figure as wide as the text with the drawing on the left and the sketch on the right."""
    fig, _ = tb.chart(brand=brand)
    width = fig.get_size_inches()[0]
    fig.clf()
    fig.set_size_inches(width, width * height)
    panels = fig.subplot_mosaic([["model", "sketch"]], width_ratios=list(widths))
    return fig, panels["model"], panels["sketch"]


def _bare(ax, xlabel: str, ylabel: str) -> None:
    """Axes for a sketch: labels, no numbers, no grid."""
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)


def _arrow(ax, start, end, colour=MUTED, style="-|>") -> None:
    ax.add_patch(
        FancyArrowPatch(
            start, end, arrowstyle=style, mutation_scale=11, color=colour, linewidth=1.2
        )
    )


def _bars(ax, slices: int) -> None:
    """Bars joined at their ends under a constant load: a bulk and `slices` bars of layer."""
    ax.set_xlim(0.0, 10.0)
    ax.set_ylim(0.0, 4.4)
    ax.axis("off")
    left, right = 0.9, 6.2
    ax.add_patch(Rectangle((left - 0.18, 0.75), 0.18, 3.0, facecolor=CONTEXT, edgecolor="none"))
    ax.add_patch(Rectangle((right, 0.75), 0.18, 3.0, facecolor=MUTED, edgecolor="none"))
    ax.add_patch(Rectangle((left, 0.85), right - left, 1.5, facecolor=BULK, edgecolor="white"))
    colours = LAYER if slices > 1 else LAYER[2:3]
    thickness = 1.3 / len(colours)
    for index, colour in enumerate(colours):
        ax.add_patch(
            Rectangle(
                (left, 2.4 + thickness * index),
                right - left,
                thickness - 0.03,
                facecolor=colour,
                edgecolor="white",
            )
        )
    _arrow(ax, (right + 0.3, 2.25), (right + 1.9, 2.25))
    ax.text(right + 2.05, 2.25, "constant\nload", color=MUTED, va="center")
    ax.text((left + right) / 2, 0.62, "one strain for all", color=MUTED, ha="center", va="top")


def two_bars(brand, height: float = 0.36):
    """Part II: two bars joined at their ends, and stress moving from the bulk to the layer."""
    fig, model, sketch = _canvas(brand, height)
    _bars(model, 1)
    model.text(3.55, 1.6, "bar 1: bulk", color=MUTED, ha="center", va="center")
    model.text(0.9, 3.85, "bar 2: layer, creeps more slowly", color=ACCENT, va="bottom")
    model.set_title("(a) The model", loc="left")

    # Two Norton bars of equal modulus under a constant mean stress, integrated by small steps.
    share, slower, exponent = np.array([0.85, 0.15]), np.array([1.0, 20.0]), 5.0
    stress, history = np.array([1.0, 1.0]), []
    for _ in range(1500):
        history.append(stress.copy())
        rate = stress**exponent / slower
        stress = stress + 0.002 * (share @ rate - rate)
    history = np.array(history)
    time = np.arange(len(history))
    steady = slower ** (1 / exponent) / (share @ slower ** (1 / exponent))
    for level in steady:
        sketch.plot(
            [0, time[-1] * 1.02], [level, level], color=CONTEXT, linewidth=0.8, linestyle="--"
        )
    sketch.plot(time, history[:, 1], color=ACCENT, linewidth=2.0)
    sketch.plot(time, history[:, 0], color=MUTED, linewidth=2.0)
    sketch.text(time[-1] * 0.7, history[-1, 1] - 0.05, "layer", color=ACCENT, va="top")
    sketch.text(time[-1] * 0.7, history[-1, 0] + 0.04, "bulk", color=MUTED, va="bottom")
    sketch.text(time[-1], steady[1] + 0.03, "steady state", color=MUTED, ha="right", va="bottom")
    sketch.annotate(
        "both start at\nthe mean stress",
        xy=(0.0, 1.0),
        xytext=(time[-1] * 0.3, 1.22),
        color=MUTED,
        va="center",
        arrowprops={"arrowstyle": "-", "color": MUTED, "linewidth": 0.6},
    )
    sketch.set_ylim(0.75, steady[1] + 0.2)
    _bare(sketch, r"Time since loading, $t$", r"Stress, $\sigma_i$")
    sketch.set_title("(b) What creep does (sketch)", loc="left")
    return fig


TWO_BARS = (
    "The model and the question. (a) Two bars are joined at their ends. They carry a constant "
    "load between them and have the same strain. Bar 2, the layer, creeps more slowly than "
    "bar 1, the bulk. (b) A sketch of what creep does, with no measured numbers: stress moves "
    "from the bulk into the layer until both creep at the same rate. The paper bounds how far "
    "the creep strain of each bar is from its steady-state line while this happens."
)


def graded_bar(brand, height: float = 0.36):
    """Part III: a section cut into slices with a graded layer, and the stress through the
    layer in steady creep against that of a uniform layer."""
    fig, model, sketch = _canvas(brand, height)
    _bars(model, 4)
    model.text(3.55, 1.6, "bulk", color=MUTED, ha="center", va="center")
    model.text(0.9, 3.85, "layer: slices harder towards the surface", color=ACCENT, va="bottom")
    model.set_title("(a) The model (not to scale)", loc="left")

    depth = np.linspace(0.0, 1.0, 200)
    graded = 1.0 + 0.9 * (np.exp(-3.0 * depth) - np.exp(-3.0)) / (1 - np.exp(-3.0))
    average = float(np.mean(graded))
    sketch.plot(
        [0, 1, 1, 1.6], [average, average, 1.0, 1.0], color=MUTED, linewidth=1.6, linestyle="--"
    )
    sketch.plot([*depth, 1.6], [*graded, 1.0], color=ACCENT, linewidth=2.2)
    sketch.text(0.08, graded[0], "graded layer", color=ACCENT, va="center")
    sketch.text(
        0.42, average + 0.03, "uniform layer with\nthe average properties", color=MUTED, va="bottom"
    )
    sketch.text(1.3, 1.03, "bulk", color=MUTED, ha="center", va="bottom")
    sketch.set_xlim(0.0, 1.6)
    sketch.set_ylim(0.8, 2.05)
    _bare(sketch, "Depth below the surface", r"Stress in steady creep, $\sigma_i^*$")
    sketch.set_xticks([0.0, 1.0], ["surface", "layer depth"])
    sketch.set_title("(b) The question (sketch)", loc="left")
    return fig


GRADED_BAR = (
    "The model and the question. (a) The section of a test bar is cut into slices that are "
    "joined at their ends and carry a constant load. The slices of the carburised layer are "
    "harder towards the surface. (b) A sketch of the stress through the layer in steady "
    "creep, with no measured numbers. An assessment that gives the layer uniform, average "
    "properties misses the higher stress at the surface. The paper asks how much that changes "
    "the creep damage at the surface, and what changes when the layer hardens under load."
)


def tube(brand, height: float = 0.4):
    """Part IV: a pressurised tube with a layer at its outer surface, and the creep strain
    rate through the wall that the hoop strain rate of the outer surface fixes."""
    fig, model, sketch = _canvas(brand, height, widths=(0.9, 1.1))
    inner, layer = 0.6, 0.84
    model.set_xlim(-1.45, 1.45)
    model.set_ylim(-1.25, 1.4)
    model.set_aspect("equal")
    model.axis("off")
    rings = np.linspace(1.0, layer, len(LAYER) + 1)
    for outer, colour in zip(rings[:-1], reversed(LAYER), strict=True):
        model.add_patch(Circle((0, 0), outer, facecolor=colour, edgecolor="white", linewidth=0.5))
    model.add_patch(Circle((0, 0), rings[-1], facecolor=BULK, edgecolor="white", linewidth=0.5))
    model.add_patch(Circle((0, 0), inner, facecolor="white", edgecolor="none"))
    for angle in np.deg2rad(np.arange(0, 360, 45)):
        way = np.array([np.cos(angle), np.sin(angle)])
        _arrow(model, tuple(0.3 * way), tuple(0.56 * way))
    model.text(0, 0, "pressure", color=MUTED, ha="center", va="center", fontsize="small")
    model.text(
        0, 1.08, "carburised layer at the outer surface", color=ACCENT, ha="center", va="bottom"
    )
    model.text(0, -1.06, "bulk of the wall", color=MUTED, ha="center", va="top")
    model.set_title("(a) The model (not to scale)", loc="left")

    radius = np.linspace(inner, 1.0, 200)
    sketch.axvspan(layer, 1.0, color=LAYER[0], linewidth=0)
    sketch.plot(radius, 1 / radius**2, color=ACCENT, linewidth=2.2)
    sketch.text((layer + 1) / 2, 2.72, "layer", color=ACCENT, ha="center", va="top")
    sketch.text(
        0.99,
        2.15,
        "fixed by the hoop strain\nrate of the outer surface,\nwhatever the wall is made of",
        color=MUTED,
        ha="right",
        va="center",
    )
    sketch.set_xlim(inner, 1.0)
    sketch.set_ylim(0.85, 2.85)
    sketch.grid(False)
    sketch.set_xticks([inner, 1.0], ["bore, $a$", "outer surface, $b$"])
    sketch.set_yticks([1.0], ["1"])
    sketch.set_xlabel(r"Radius, $r$")
    sketch.set_ylabel(
        "Equivalent creep strain rate,\n"
        + r"$\dot{\bar{\varepsilon}}^c(r) \,/\, \dot{\bar{\varepsilon}}^c(b)$"
    )
    sketch.set_title("(b) Steady creep", loc="left")
    return fig


TUBE = (
    "The model and the question. (a) A long tube with closed ends carries an internal "
    "pressure. Its creep strength rises towards the outer surface, where the carburised layer "
    "is. (b) In steady creep the equivalent creep strain rate at each radius follows from the "
    "hoop strain rate of the outer surface, whatever the wall is made of. The curve is drawn "
    "for a bore of 0.6 of the outer radius, chosen for illustration. The paper asks what the "
    "stress state is at the free surface and in the layer, and what hoop strain the tube can "
    "take before creep damage reaches through the layer."
)
