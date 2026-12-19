"""Section 2, second half: the supporting results, which are known or follow in a few lines.
They are stated here without proof; Appendix A proves them."""

from __future__ import annotations

import tabard as tb

from context import Context
from wording import text


def section(paper: Context) -> list:
    n = paper.numbered
    return [
        "### What is known {#sec:known}",
        text(
            "Three results set the scene. They are known for a wall of one material, or",
            "follow in a few lines for a wall of any grading, and none is claimed as new.",
            "They are machine-checked in Lean like the rest; their proofs are in Appendix A",
            "and the Lean theorems behind them in Appendix B.",
        ),
        tb.equation(
            "integral_a^b 2 r sigma_z dif r = b^2 sigma_r (b) - a^2 sigma_r (a) "
            "= p_a a^2 - p_b b^2",
            label="eq:ends",
        ),
        n.statement(
            "closed-ends",
            """If the axial stress is the mean of the radial and hoop stresses at every radius,
            which is what the flow rule gives when the axial creep rate is zero, then the
            axial force is that of the pressures on closed ends, @eq:ends, for any variation
            of the creep law through the wall.""",
        ),
        text(
            "The steady state with no axial creep is therefore that of a closed-ended tube,",
            "with a layer as without one.",
        ),
        tb.equation(
            "abs(b u(b) - r u(r)) <= M (b^2 - r^2) / 2",
            label="eq:kinematic",
        ),
        tb.equation(
            "dot(overline(epsilon))^c (r) = 2 / sqrt(3) (b / r)^2 dot(epsilon)_theta (b)",
            label="eq:record",
        ),
        n.statement(
            "surface-strain",
            """If the sum of the radial and hoop strains stays within $M$ of zero through the
            wall, then @eq:kinematic holds at every radius. In the steady state the sum of
            the two strain rates is zero, $r dot(u)$ is the same at every radius, and the
            equivalent creep strain rate at radius $r$ is given by the hoop strain rate of
            the outer surface, @eq:record, whatever the wall is made of.""",
        ),
        text(
            "This is the counterpart of the strain result of Part III: every depth has the",
            "creep strain rate that the diameter records, times a factor of geometry alone,",
            "and the strength of a layer does not enter.",
        ),
        tb.equation(
            "overline(sigma) (r) = sqrt(3) / 2 (p_a - p_b) (kappa (r) r^(-2 / n)) / W, quad "
            "W = integral_a^b kappa (s) s^(-1 - 2 / n) dif s",
            label="eq:steady",
        ),
        tb.equation(
            "W = sum_j w_j kappa_j, quad w_j = n / 2 (a_j^(-2 / n) - b_j^(-2 / n)), quad "
            "dot(overline(epsilon))^c (r) = 1 / r^2 [(sqrt(3) (p_a - p_b)) / (2 W)]^n",
            label="eq:rings",
        ),
        n.statement(
            "steady",
            """In the steady state the von Mises stress is $c kappa (r) r^(-2 \\/ n)$ for one
            constant $c$, and equilibrium fixes $c$: @eq:steady. For a wall of uniform rings,
            ring $j$ from $a_j$ to $b_j$ with strength $kappa_j$, the integral is the sum in
            @eq:rings, and the equivalent creep strain rate is the last expression there.""",
        ),
        text(
            "The rings share the pressure difference in proportion to $w_j kappa_j$, which is",
            "the steady state of bars in parallel with shares $w_j$ and strengths $kappa_j$",
            "in the reduced stress $overline(sigma) r^(2 \\/ n)$ (Part II); in a thin wall the",
            "shares tend to the thicknesses of the rings. Steady creep of graded cylinders",
            "has a literature of its own, which was not reviewed for this part, and the",
            "formula is not claimed as new; for a power-law grading it reduces to the earlier",
            "closed form [@cakstins2020].",
        ),
    ]
