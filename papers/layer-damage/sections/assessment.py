"""Section 7: what follows for an assessment, and what is not shown."""

from __future__ import annotations

from context import Context
from facts import facts, span
from wording import sig, steps, text


def section(paper: Context) -> list:
    n = paper.numbered
    f = facts(paper)
    sideways_strain = max(
        case["sideways_strain"]
        for row in paper.results["sideways_stress"]["rows"]
        for case in row["cases"].values()
    )
    return [
        "## What follows for an assessment {#sec:assessment}",
        steps(
            "**Strain.** The creep strain to use for damage at the surface is the creep "
            "strain of the section, corrected by the start over-strain of the layer and "
            f"uncertain by the allowance ({n.name('measured')}). No separate calculation of "
            "the strain in the layer is needed, and the strength of the layer matters to "
            "its damage only through the creep rate of the section and through any "
            "dependence of ductility on stress.",
            "**Ductility.** A single ductility for the layer does not describe the "
            f"published cracking. The {f.tests} sectioned tests give an effective ductility "
            "that rises about linearly from the surface to "
            f"{span([row['strain_at_carburised_depth'] for row in f.full], 3)} % at the "
            "carburised depth. Damage at a chosen depth, for instance a depth of crack that "
            "an assessment will tolerate, can be read from such a profile.",
            "**Rate.** The cracking depended on creep strain and hardly on creep rate over "
            f"a range of {span(f.rate_ratios)} in rate, which is what a ductility on a lower "
            "shelf would give.",
            "**Uniform layer.** A uniform layer with the mean strength is exact for the "
            "creep rate (Part II) and, with a ductility that falls with stress, understates "
            f"the damage rate at the surface by {span(f.surface_factors)} "
            f"({n.name('stress-modified')}).",
            "**Tests against plant.** A specimen carburised before loading and a layer "
            "formed under load differ in the creep strain of the layer at the same creep "
            f"strain of the section, by up to about "
            f"{sig(max(f.precarburised) + max(f.lag_at_test_stress), 1)} % strain at the "
            f"stresses of the tests ({n.name('service')}). The pre-carburised specimen is "
            "the more severe for the layer where the layer starts over-stressed.",
            "**Radial and hoop stress.** In a round test bar these vanish in the steady "
            f"state ({n.name('bar-steady')}). Before it they add at most "
            f"{sig(100 * sideways_strain, 1)} % strain to the allowance and lower the damage "
            "counted at the surface by a few per cent (@sec:sideways), so a uniaxial reading "
            "of the tests is slightly on the safe side for the layer.",
        ),
        text(
            "**What is not shown.** The model is uniaxial and has no cracks in it: a cracked",
            "slice still carries load, and the stress ahead of a crack is not raised. The",
            "hardness profiles are assumed shapes between a published peak and a published",
            "depth, and creep strength is taken as proportional to hardness. The effective",
            "ductility is read from mean crack depths whose scatter within a specimen is",
            "about half the mean, and from one laboratory. The stress-modified ductility was",
            "fitted to another cast at higher temperatures. The corollary on hardening under",
            "load is proved for a layer hardened at once and observed in the solver",
            "otherwise. The round bar of @sec:sideways takes its plastic strain from bars in",
            "parallel and has no residual stress from carburising. Nothing here has been",
            "compared with a pressurised component: the multiaxial stress state of a",
            "cylinder, and a ductility that depends on triaxiality, are the subject of",
            "Part IV.",
        ),
    ]
