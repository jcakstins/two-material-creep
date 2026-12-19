"""Section 5: before the steady state."""

from __future__ import annotations

import tables
from context import Context
from facts import facts, span
from wording import sig, text


def section(paper: Context) -> list:
    n = paper.numbered
    results = paper.results
    f = facts(paper)
    before = results["before_the_steady_state"]
    plain = [100 * case["surface_lag_end"] for run in f.plain_runs for case in run]
    errors = [case["steady_stress_error"] for run in f.layered_runs + f.plain_runs for case in run]
    highest = max(
        case["surface_triaxiality_largest"] for run in f.layered_runs + f.plain_runs for case in run
    )
    return [
        "## Before the steady state {#sec:transient}",
        text(
            "A tube loaded elastically starts with Lamé's stresses, which are highest at the",
            "bore, and creep moves stress outwards until the steady state is reached. A harder",
            "outer layer takes more still. Until then the layer creeps more slowly than",
            f"@eq:record says, and {n.name('surface-strain')} bounds the difference by an",
            "elastic strain without giving its size. A solver written for this part gives",
            "it: isotropic elasticity with Poisson's ratio",
            f"{sig(before['poisson'], 1)} (assumed) and the modulus of the cast as received,",
            "one displacement for each ring edge and one axial strain, with the creep strains",
            "of the rings integrated in time. At the start it reproduces Lamé's solution, and",
            "at the end the steady state of @eq:steady to within",
            f"{sig(100 * max(errors), 1)} % in stress.",
        ),
        tables.transient(results),
        text(
            "Three things are seen in every case. The von Mises stress at the surface only",
            "rises. The creep strain of the layer ends behind what the diameter records, by",
            f"{span(f.lags())} % strain with a layer against {span(plain)} % without one, and",
            "by the same amount whether the layer is there at loading or hardens under the",
            "held pressure: as in Part III, the lag depends on the stress the layer has to",
            "gain and not on when it gains it. It is",
            f"{span(f.lag_over_elastic(), 3)} times that gain of stress over Young's modulus.",
            "And the triaxiality at the surface stays at or below its steady value",
            f"(the highest seen is {sig(highest, 3)}), so that the factor $F_0$ is the lowest",
            "the surface sees.",
        ),
        text(
            f"The lags are for a reference stress of {f.reference_stress:.0f} MPa and scale",
            "with it. They are of the size found for the bar in Part III, and the same",
            "caution applies: a specimen or tube carburised first and then loaded beyond",
            "yield starts with other stresses, which this elastic loading does not cover.",
            "These are observations of the solver and not theorems.",
        ),
    ]
