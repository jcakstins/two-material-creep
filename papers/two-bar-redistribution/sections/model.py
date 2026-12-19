"""Section 2: the model."""

from __future__ import annotations

import tabard as tb

from context import Context
from wording import text


def section(paper: Context) -> list:
    n = paper.numbered
    return [
        "## The model {#sec:model}",
        text(
            "Two bars are joined at their ends. Bar $i$ has Young's modulus $E_i$, a share",
            "$phi_i$ of the total cross-section, stress $sigma_i$, creep law $f_i$ (creep",
            "strain rate as a function of stress) and creep strain $c_i$ accumulated in the",
            "dwell. In the application bar 1 is the bulk and bar 2 the layer. The bars carry",
            "the mean stress $P$ between them and have the same total strain:",
        ),
        tb.equation(
            "phi_1 sigma_1 + phi_2 sigma_2 = P, quad "
            "sigma_1 / E_1 + c_1 = sigma_2 / E_2 + c_2 + m, quad D^+ c_i = f_i (sigma_i), quad "
            "c_i (0) = 0",
            label="eq:model",
        ),
        text(
            "$D^+$ is the right derivative, as in the earlier paper. The *mismatch strain* $m$",
            "is the amount by which the stress-free length of bar 2 exceeds that of bar 1 at",
            "the start of the dwell, as a strain. It is zero after elastic loading. Plastic",
            "strain on loading, a difference in thermal expansion and a residual stress all",
            "enter through $m$, so the results hold for any start of the dwell. The creep laws",
            "are assumed non-decreasing in stress and nothing more, unless a result says",
            "otherwise; they extend to compression as odd functions. Creep damage is ductility",
            "exhaustion, the creep strain rate over the ductility, integrated over the dwell.",
        ),
        text(
            "A *steady-state stress* of bar 2 is a stress $sigma_2^*$ at which both bars creep",
            "at the same rate: $f_2 (sigma_2^*) = f_1 (sigma_1^*)$ with",
            "$sigma_1^* = (P - phi_2 sigma_2^*) \\/ phi_1$. That common rate is written",
            "$dot(epsilon)^*$.",
        ),
        n.statement(
            "comparison",
            """Let $u$ and $v$ be continuous on $[0, T]$ with right derivatives on $[0, T)$.
            If $u(0) <= v(0)$, and $D^+ u(t) <= D^+ v(t)$ at every instant at which
            $u(t) > v(t)$, then $u <= v$ on $[0, T]$.""",
        ),
        text(
            "This is the one tool of the proofs below. It is proved in the earlier paper",
            "[@cakstins2026] and needs no Lipschitz condition on the creep laws.",
        ),
    ]
