"""Section 7: what follows for an assessment, and what is not shown."""

from __future__ import annotations

from context import Context
from facts import RATE_FREE, facts, span
from wording import sig, steps, text


def section(paper: Context) -> list:
    n = paper.numbered
    f = facts(paper)
    return [
        "## What follows for an assessment {#sec:assessment}",
        steps(
            "**Strain.** In the steady state the creep strain rate at any depth of a "
            "pressurised wall follows from the hoop strain rate of the outer surface and the "
            f"radius alone ({n.name('surface-strain')}). No property of the layer is needed "
            "for the strain rate in it.",
            "**Stress.** The wall is bars in parallel in the reduced stress "
            f"({n.name('steady')}). A uniform layer with the mean strength by the shares "
            "$w_j$ is exact for the creep rate and for the bulk, and understates the stress "
            f"at the surface by a factor of {span(f.over('surface_over_uniform'), 3)} for the "
            "published layers, as in the bar.",
            "**Multiaxial ductility.** At a surface with no pressure on it the factor is "
            f"$F_0$, {sig(f.surface_factor[RATE_FREE], 2)} for the constants of a ductility "
            "that does not depend on rate, with or without a layer "
            f"({n.name('stress-state')}). A layer does not raise the triaxiality within "
            f"itself ({n.name('layer-triaxiality')}). An assessment of the layer can take "
            "the stress state of the surface of a plain tube.",
            "**Where the damage is.** Without a layer the damage rates at the surface and at "
            "the bore are close for these constants. A layer with a lower ductility moves "
            f"the damage to the surface ({n.name('surface-damage')}), and its own strength "
            "buys back only the reduction of the creep rate of the whole wall, a factor of "
            f"{span(f.over('rate_reduction'))} for these tubes.",
            "**Tests against plant.** If Spindler's factor holds in the layer, uniaxial "
            "tests on carburised bars overstate the strain reading a carburised tube can "
            "reach, by the geometric factor and $F_0$ together (@sec:cracking). A sectioned "
            "test on a pressurised carburised tube would settle "
            "which constants apply to the layer.",
        ),
        text(
            "**What is not shown.** The numbers are for illustrative tube sizes and a layer",
            "on the outer surface with the pressure inside; a layer on a pressurised surface",
            "is covered by the statements but not by the numbers. The hardness profiles are",
            "assumed shapes, and creep strength is taken as proportional to hardness. The",
            "wall has no cracks in it. Loading is elastic, with one modulus through the wall;",
            "plastic loading, thermal stress and cyclic loading are left out. The time",
            "before the steady state is treated by a solver only: the bounds of Part II have",
            "no proved counterpart here. Spindler's constants were fitted to bulk steel.",
            "Nothing has been compared with a test on a tube.",
        ),
    ]
