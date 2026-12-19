"""Section 6: radial and hoop stress in the round test bar, which bars in parallel leave out."""

from __future__ import annotations

import tables
from context import Context
from facts import span
from wording import sig, text


def section(paper: Context) -> list:
    n = paper.numbered
    study = paper.results["sideways_stress"]
    cases = [case for row in study["rows"] for case in row["cases"].values()]

    def over(key: str) -> list[float]:
        return [case[key] for case in cases]

    def damage(where: str) -> list[float]:
        return [d[where] for case in cases for d in case["damage_over_uniaxial"].values()]

    ratio = over("hoop_over_axial_carried")
    assert all(study["thin_layer_ratio"] <= r <= 0.0 for r in ratio), "within the thin-layer value"
    assert max(abs(case["surface_hoop_at_end"]) for case in cases) < 0.02 * study["load"]
    assert all(abs(case["surface_axial_at_end_over_steady"] - 1.0) < 5e-3 for case in cases)
    return [
        "## A check: radial and hoop stress in the test bars {#sec:sideways}",
        text(
            "Everything above treats the test bar as bars in parallel. That the radial and",
            "hoop stresses of @sec:bar matter little in a uniaxial specimen is known. To",
            "confirm it for these layers and give the sizes, the 7 mm bar was solved as rings",
            "with all three stresses, for the four published layers, graded by hardness, at",
            f"{study['load']:.0f} MPa (@tbl:sideways). Poisson's ratio is taken as",
            f"{sig(study['poisson'], 1)} in layer and bulk. The dwell starts in four ways:",
            "after elastic loading; after plastic loading in which the tensile strength of",
            "each ring follows its hardness, or reaches the published ratio of proof stresses",
            "at the surface; and with the layer hardening under load while the specimen",
            f"creeps by {100 * study['hardening_strain']:g} %.",
        ),
        tables.sideways(paper.results),
        text(
            "While the layer carries more axial stress than the core it is in hoop",
            f"compression, by {span([-r for r in ratio])} of the difference, close to the",
            f"{sig(-study['thin_layer_ratio'], 3)} of {n.name('thin-layer')} for a thin layer",
            "that does not yet creep sideways. At this load that is",
            f"{span([-v for v in over('surface_hoop_lowest')])} MPa. It lowers the triaxiality",
            f"at the surface to {span(over('surface_triaxiality_lowest'))} of its uniaxial",
            "value and raises the von Mises stress there to at most",
            f"{sig(max(over('surface_mises_over_axial_highest')), 3)} times the axial stress.",
            "The core is held out by the layer and gains a radial tension of at most",
            f"{sig(max(over('axis_radial_highest')), 1)} MPa, which raises its triaxiality by",
            f"at most {sig(100 * (max(over('axis_triaxiality_highest')) - 1), 1)} %. As the bar",
            "approaches the steady state these stresses die away, as",
            f"{n.name('bar-steady')} requires: when the specimen has crept",
            f"{100 * study['dwell_strain']:g} % the hoop stress at the surface is under",
            f"{sig(max(abs(v) for v in over('surface_hoop_at_end')), 1)} MPa and the axial",
            "stresses are those of bars in parallel to within",
            f"{sig(100 * max(abs(v - 1) for v in over('surface_axial_at_end_over_steady')), 1)}",
            "%.",
        ),
        text(
            "**What this changes.** Two things, both small. The creep strain of the surface",
            "ring differs from @eq:slice by the sideways term of @sec:bar, at most",
            f"{sig(100 * max(over('sideways_strain')), 1)} % strain here, which is to be added",
            "to the allowance. And a multiaxial ductility rule sees a stress state that is",
            "not uniaxial for a while. Counting damage by ductility exhaustion with",
            "Spindler's factor [@spindler2004] and each of its three published sets of",
            "constants, the damage of the surface ring over the dwell is",
            f"{span(damage('surface'))} of the uniaxial count, and that of the axis",
            f"{span(damage('axis'), 3)}. Leaving the sideways stresses out therefore",
            "overstates the damage of the layer by a few per cent and understates that of",
            "the core by about one per cent or less: the bars in parallel are slightly on the",
            "safe side for the layer.",
        ),
        text(
            "**Limits.** The plastic strain from loading is taken as axial, from bars in",
            "parallel; plastic flow under the hoop stress itself is not modelled. Spindler's",
            "factor was fitted to bulk material. A residual stress left by carburising, or by",
            "a difference in thermal expansion, is another start to the dwell: by",
            f"{n.name('bar-steady')} it too has gone in the steady state, but its size is not",
            "known to us and it is not computed here.",
        ),
    ]
