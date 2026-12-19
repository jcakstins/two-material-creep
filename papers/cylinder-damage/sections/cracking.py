"""Section 6: what the uniaxial cracking would mean in a tube."""

from __future__ import annotations

import tabard as tb

import tables
from context import Context
from facts import RATE_FREE, facts, span
from wording import text


def section(paper: Context) -> list:
    n = paper.numbered
    f = facts(paper)
    geometry = [row["strain_over_ductility"] for row in paper.results["cracking_in_a_tube"]["rows"]]
    return [
        "## From the uniaxial tests to a tube {#sec:cracking}",
        text(
            "Part III read the published crack depths as an effective uniaxial ductility",
            "$d(x)$ that rises with depth $x$ below the surface, to",
            f"{span(f.uniaxial_strain, 3)} % at the carburised depth in the three treatments",
            "with six or more tests [@cakstins2026c]. If a slice at depth $x$ of a tube",
            "cracks when its equivalent creep strain reaches $d(x)$ times the multiaxial",
            f"factor, then by {n.name('surface-strain')} the hoop creep strain of the outer",
            "surface at which the cracking reaches that depth is",
        ),
        tb.equation(
            "epsilon_theta (b) = sqrt(3) / 2 ((b - x) / b)^2 F d(x)",
            label="eq:tube",
        ),
        text(
            f"with $F$ at least $F_0$ ({n.name('stress-state')}) and within a few per cent of",
            "it in a thin layer (@tbl:ductility). @tbl:cracking uses $F_0$.",
        ),
        tables.tube_cracking(paper.results),
        text(
            "The geometric factor $sqrt(3) (b - x)^2 \\/ (2 b^2)$ is",
            f"{span(geometry, 3)} for these tubes, and the factor $F_0$ is",
            f"{span(list(f.surface_factor.values()))}. Together they put the hoop strain at",
            f"{span(f.hoop_strain[RATE_FREE])} % for the constants that go with a ductility",
            "that does not depend on rate, which is what the uniaxial cracking, hardly",
            "dependent on rate, points to (Part III), against",
            f"{span(f.uniaxial_strain, 3)} % in the uniaxial test. A",
            "pressurised tube would crack through its carburised layer at roughly half the",
            "strain reading of the uniaxial test, where the strain reading is the hoop strain",
            "of the outer surface.",
        ),
        text(
            "This is a prediction and not a result. It assumes that Spindler's factor, fitted",
            "to bulk steel, holds for carburised material; that the effective ductility of",
            "Part III, which includes whatever a growing crack does to the stress ahead of",
            "it, transfers from a bar to a tube; and the steady state. An interrupted test on",
            "a pressurised carburised tube, sectioned as the uniaxial tests were, would check",
            "it directly, and would tell the three sets of constants apart: they give hoop",
            f"strains from {span([x for v in f.hoop_strain.values() for x in v])} %.",
        ),
    ]
