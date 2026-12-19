"""Section 6: a layer that hardens under load."""

from __future__ import annotations

import tabard as tb

import tables
from context import Context
from facts import facts, signed, span
from wording import proof, sig, text


def section(paper: Context) -> list:
    n = paper.numbered
    results = paper.results
    f = facts(paper)
    rows = results["carburised_in_service"]["rows"]
    reached = [lag["largest"] / row["lag_bound"] for row in rows for lag in row["lag"].values()]
    least = min(lag["least"] for row in rows for lag in row["lag"].values())
    assert max(reached) <= 1.0 + 1e-6 and least >= -1e-12, "the corollary's bounds hold"
    return [
        "## Carburised under load {#sec:service}",
        text(
            "The specimens of @sec:cracking were carburised without load and loaded",
            "afterwards, some beyond the proof stress of the bulk. A component in plant is",
            "loaded first and carburises over years under that load. The layer then forms at",
            "the stress of the metal around it and gains stress only as it hardens and the",
            "section creeps. Whether damage read from pre-carburised specimens carries over",
            "to plant depends on what that does to the creep strain of the layer.",
        ),
        tb.equation(
            "0 <= epsilon (t) - epsilon (0) - c_L (t) = (sigma_L (t) - P) / E <= "
            "(P (rho - 1) (1 - phi)) / (E (1 + phi (rho - 1)))",
            label="eq:lag",
        ),
        n.statement(
            "service",
            """Let all slices have one modulus $E$ and be loaded while alike, so that each
            starts at the mean stress $P$. Let a layer of share $phi$ then harden under the
            held load, to a creep strength $rho$ times that of the bulk. While the stress
            $sigma_L$ of the layer stays between $P$ and its final steady-state value, its
            creep strain $c_L$ is below the creep strain of the specimen by the amount in
            @eq:lag, which is not negative and is at most the right side of @eq:lag.""",
        ),
        proof(
            f"The equality is {n.name('slice-strain')} with $sigma_L (0) = P$; its proof uses",
            "only the shared strain, so it holds while the creep law changes. The final",
            "steady-state stress of the layer is $rho P \\/ (1 + phi (rho - 1))$.",
        ),
        text(
            "The condition on the stress is proved in Part II for a uniform layer hardened at",
            "once (two bars, with the bulk as the bar that starts above its steady-state",
            "stress) and is observed in the solver for a layer that hardens gradually. So the",
            "effect of carburising under load has a sign and a bound: the layer lags the",
            "section, by no more than an elastic strain. @tbl:service gives the size for a",
            "layer of the published share and a creep strength in the range that the",
            "published creep rates need (Part II). The layer was hardened at once, and in",
            "proportion to time while the specimen crept by 0.1 % and by 1 %; the three gave",
            "the same lag to the figures shown.",
        ),
        tables.service(results),
        text(
            "In every case the creep strain of the layer stayed at or below that of the",
            "specimen and ended below it by the bound of @eq:lag, whether the layer hardened",
            "at once or slowly. The lag is",
            f"{span(f.lag_at_test_stress)} % strain at 240 MPa and",
            f"{span(f.lag_at_low_stress)} % at 100 MPa; it is proportional to the load. For",
            "the specimens carburised before loading, Part II found a start over-strain of",
            f"the layer between {signed(min(f.precarburised), 1)} and",
            f"+{sig(max(f.precarburised), 1)} % strain from the published tensile data. So at",
            "one creep strain of the section, the layer of a pre-carburised specimen can have",
            "up to about",
            f"{sig(max(f.precarburised) + max(f.lag_at_test_stress), 1)} % more creep strain",
            "than a layer formed under the same load. Against an effective ductility that is",
            "below 1.5 % throughout the layer (@sec:cracking), that is not small.",
        ),
        text(
            "Two things limit this comparison. Before the surface carburises it creeps as",
            "bulk material and accumulates damage against the ductility it has then, which",
            "is not counted here. And the lag is an elastic strain, so it is smaller at the",
            "lower stresses of plant, in proportion.",
        ),
    ]
