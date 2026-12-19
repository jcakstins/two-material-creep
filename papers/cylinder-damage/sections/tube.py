"""Section 4: numbers for the published layers on a tube."""

from __future__ import annotations

import math

import tabard as tb

import figures
import tables
from context import Context
from facts import RATE_FREE, facts, span
from wording import sig, text


def _change_to_the_bore(wall: dict) -> float:
    """Largest change of the plotted ratio between the edge of the figure and the bore,
    rounded up to the second decimal place."""
    depth = wall["depth_over_carburised"]
    edge = next(i for i, d in enumerate(depth) if d >= wall["depths_shown"])
    change = max(
        max(abs(value - curve[edge]) for value in curve[edge:])
        for curve in wall["stress_over_plain"].values()
    )
    return math.ceil(100.0 * change) / 100.0


def section(paper: Context) -> list:
    n = paper.numbered
    results = paper.results
    f = facts(paper)
    wall = results["through_the_wall"]
    by_weight = [s["mean_strength"] / s["mean_strength_by_thickness"] for s in f.shapes]
    plain = [row["surface_over_bore_damage_plain"][RATE_FREE] for row in f.plain]
    layered = [s["surface_over_bore_damage"][RATE_FREE] for s in f.shapes]
    return [
        "## The published layers on a tube {#sec:tube}",
        text(
            "The four carburised layers of the tests used in Parts II and III",
            "[@eatonmckay2022] are put on the outer surface of a tube, with a creep strength",
            "proportional to hardness and the three assumed shapes of the hardness profile",
            f"used there. The tube sizes are illustrative: a wall of {sig(f.wall, 1)} mm and",
            "ratios of outer to inner radius of",
            f"{', '.join(sig(r, 3) for r in f.radius_ratios[:-1])} and",
            f"{sig(f.radius_ratios[-1], 3)}. The creep exponent is that of the cast as",
            f"received, {sig(results['creep_exponent'], 3)}. As in Part II, the layer is the",
            "published carburised depth, and the hardened tail below it is kept with its own",
            "strength in both the graded and the uniform case.",
        ),
        tables.tubes(results),
        text(
            f"The layer is {span([100 * s for s in f.over('layer_share')])} % of the wall by",
            f"the shares of {n.name('steady')}, and lowers the creep rate of the tube by a",
            f"factor of {span(f.over('rate_reduction'))}: less than in the 7 mm test bars,",
            "where the same layers are a larger part of the section. The stress it carries is",
            "another matter. The von Mises stress at the surface is",
            f"{span(f.over('surface_stress_over_plain'))} times that of the tube without a",
            "layer, while the bore is relieved by",
            f"{span([100 * (1 - s) for s in f.over('bore_stress_over_plain')])} %. The",
            "equivalent uniform layer gives the creep rate and the bore stress exactly",
            f"({n.name('uniform')}) and understates the surface stress by a factor of",
            f"{span(f.over('surface_over_uniform'), 3)}, as for the bar. With the published",
            f"stress exponent of {sig(results['steady_state']['stress_exponent'], 3)} for a",
            "ductility that falls with stress [@spindler2006], that is a damage rate at the",
            f"surface {span(f.over('damage_rate_over_uniform'))} times the uniform layer's.",
            "The mean strength by the shares of the cylinder differs from the mean by",
            f"thickness by at most {sig(100 * (1 - min(by_weight)), 1)} %: for these walls the",
            "bars of Part II are an accurate model of the layer.",
        ),
        tb.figure(
            figures.through_the_wall(results),
            caption=(
                "von Mises stress in the outer part of the wall of the tube with a radius "
                f"ratio of {sig(wall['radius_ratio'], 3)}, as a ratio to the same tube "
                "without a layer at the same depth. The heavier High Mn layer is shown graded "
                "(error-function profile) and as its equivalent uniform layer. From the "
                "right-hand edge to the bore the ratio changes by less than "
                f"{sig(_change_to_the_bore(wall), 1)}."
            ),
            label="fig:wall",
        ),
        tables.ductility(results),
        text(
            "@fig:wall shows the stress as a ratio to the tube without a layer: about doubled",
            "at the surface, and understated there by the uniform layer. The stress state is",
            "almost unchanged, so it is given in @tbl:ductility and not drawn. For the tube of",
            "@fig:wall the triaxiality stays within",
            f"{sig(100 * wall['largest_departure']['triaxiality'], 2)} % and Spindler's factor",
            f"within {sig(100 * wall['largest_departure']['factor'], 2)} % of the values",
            "without a layer at every depth. At the surface the triaxiality is",
            "$1 \\/ sqrt(3)$ in every case",
            f"({n.name('stress-state')}). At the carburised depth the layer lowers it in the",
            f"third decimal place ({n.name('layer-triaxiality')}), and at the bore likewise.",
            "The multiaxial factor in the layer is therefore that of the surface of a plain",
            "tube, to within a few per cent, and the whole effect of the layer on its own",
            "damage is through its stress, its creep rate and its uniaxial ductility.",
        ),
        tables.factors(results),
        text(
            f"The factor at a free surface, {span(list(f.surface_factor.values()))} for the",
            "three sets of constants, is the same for every tube. It says that a surface",
            "under the biaxial stress of a pressurised tube has about half to two thirds of",
            "its uniaxial ductility, with or without a layer. The last two columns of",
            "@tbl:factors compare the surface with the bore",
            f"({n.name('surface-damage')}). Without a layer, and with the constants for a",
            "ductility that does not depend on rate, the higher creep rate of the bore and",
            "the lower ductility factor of the surface nearly cancel: the ratio is",
            f"{span(plain)}. A layer with the earlier ductility, 3.5 times below the bulk's",
            "[@cakstins2020], makes the surface the site of damage by a factor of",
            f"{span(layered)}. The time for the surface to reach a given damage is then",
            f"{span(f.over('surface_time_over_plain'))} of that of the tube without a layer.",
        ),
    ]
