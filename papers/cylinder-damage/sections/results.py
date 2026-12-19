"""Section 3: the findings, each with a proof in ordinary mathematics."""

from __future__ import annotations

import tabard as tb

from context import Context
from wording import proof, text


def section(paper: Context) -> list:
    n = paper.numbered
    return [
        "## Findings: what a layer does to the stress state and to damage {#sec:results}",
        text(
            "What the four results of this section say about a layer was not found in the",
            "literature searched, which did not cover graded cylinders. Each is",
            "machine-checked in Lean unless marked otherwise; Appendix B gives the Lean",
            "theorem behind each. The proofs printed here are short accounts for the reader",
            "and were not themselves machine-checked.",
        ),
        "### The stress state and the ductility factor {#sec:state}",
        tb.equation(
            "overline(sigma) = sqrt(3) / 2 (sigma_theta - sigma_r), quad "
            "sigma_m / overline(sigma) = 1 / sqrt(3) + sigma_r / overline(sigma), quad "
            "sigma_theta / overline(sigma) = 2 / sqrt(3) + sigma_r / overline(sigma)",
            label="eq:state",
        ),
        tb.equation(
            "epsilon_f^* / epsilon_f = F_0 exp[-(p + (3 q) / 2) sigma_r / overline(sigma)], "
            "quad F_0 = exp[-(2 / sqrt(3) - 1) p - (sqrt(3) - 1) / 2 q]",
            label="eq:factor",
        ),
        n.statement(
            "stress-state",
            """With no axial creep and $sigma_theta > sigma_r$, the von Mises stress, the
            triaxiality and the largest principal stress are given by @eq:state, and
            Spindler's factor by @eq:factor. At a surface with no pressure on it the factor is
            $F_0$. Where the radial stress is compressive, and $p + 3 q \\/ 2 >= 0$, the factor
            is at least $F_0$.""",
        ),
        proof(
            "Put $sigma_z = (sigma_r + sigma_theta) \\/ 2$ into the von Mises stress and the",
            "mean stress, and the two ratios of @eq:state into @eq:spindler.",
        ),
        text(
            "The proof is short, and @eq:state is the familiar stress state of plane strain.",
            "What it says about a layer is the finding. The stress state at a point of the",
            "wall, as a multiaxial ductility rule sees it,",
            "is the one ratio $sigma_r \\/ overline(sigma)$. At a free surface that ratio is",
            "zero. The triaxiality there is $1 \\/ sqrt(3)$ and the factor is $F_0$, which",
            "depends on $p$ and $q$ and on nothing else: not on the wall thickness, the creep",
            "exponent, or the presence or the strength of a layer. With the pressure inside,",
            "the radial stress is compressive through the wall, so the free outer surface has",
            "the lowest ductility factor of the wall.",
        ),
        "### Triaxiality within the layer {#sec:layer}",
        tb.equation(
            "(sigma_r (r)) / (overline(sigma) (r)) <= -n / sqrt(3) [1 - (r / b)^(2 / n)]",
            label="eq:layer",
        ),
        n.statement(
            "layer-triaxiality",
            """In the steady state with a free outer surface, let the creep strength not fall
            from the radius $r$ to the surface. Then @eq:layer holds, with equality if the
            strength is uniform from $r$ to the surface.""",
        ),
        proof(
            "By @eq:equilibrium and @eq:state the radial stress at $r$ is minus the integral",
            "of $2 overline(sigma) \\/ (sqrt(3) s)$ from $r$ to $b$, and by @eq:steady",
            "$overline(sigma) (s)$ there is at least $c kappa (r) s^(-2 \\/ n)$.",
        ),
        text(
            "The right side of @eq:layer is the value in a wall with no layer at all: it does",
            "not contain the strength. A uniform outer layer therefore has exactly the",
            "triaxiality of the plain wall at every depth within itself, whatever its",
            "strength, and a layer that hardens towards the surface has less. By",
            f"{n.name('stress-state')} the ductility factor in the layer is then at or above",
            "that of the plain wall at the same depth. For a thin layer both differ little",
            "from the surface values: the right side of @eq:layer is about",
            "$-2 x \\/ (sqrt(3) b)$ at a depth $x$. These two statements are what the earlier",
            "analysis saw in its numbers [@cakstins2020].",
        ),
        "### The equivalent uniform layer in a tube {#sec:uniform}",
        n.statement(
            "uniform",
            """Replace the rings of a layer by one uniform layer with the strength
            $overline(kappa) = sum w_j kappa_j \\/ sum w_j$, the sums over the layer. The creep
            rate at every radius and the stresses outside the layer are unchanged. Within the
            layer the von Mises stress of ring $j$ is $kappa_j \\/ overline(kappa)$ times that
            of the uniform layer at the same radius, and with a ductility that falls as
            stress to the power $m_1$ the damage rate is $(kappa_j \\/ overline(kappa))^(m_1)$
            times as high.""",
        ),
        proof(
            "$W$ is unchanged, and by @eq:steady the layer enters every other quantity",
            "through $W$ alone. The rest is the uniform-layer theorem of Part II (its",
            "statements G1 and G2) and the damage rate against a uniform layer of Part III",
            "(its statement D5), with the shares $w_j$.",
        ),
        text(
            f"This carries the uniform layer of Part II over to a tube through {n.name('steady')}:",
            "an averaged layer is exact for the creep rate and for the bulk, and understates",
            "the stress where the layer is strongest. @sec:tube gives the size for the",
            "published layers.",
        ),
        "### Damage at the surface {#sec:damage}",
        tb.equation(
            't_"layer" / t_"plain" = 1 / f (W / W_0)^n, quad '
            "(dot(D) (b)) / (dot(D) (a)) = (a / b)^2 (d(a) F(a)) / (d(b) F_0)",
            label="eq:damage",
        ),
        n.statement(
            "surface-damage",
            """Let the uniaxial ductility be $d(r)$, a property of the depth. In the steady
            state the time for the outer surface to reach a given damage, over that of the
            same tube without a layer and with a surface ductility $f$ times higher, is the
            first expression of @eq:damage, where $W_0$ is $W$ without the layer. The damage
            rate at the surface over that at the bore is the second, where $F(a)$ is the
            factor of @eq:factor at the bore.""",
        ),
        proof(
            "Divide the creep rate of @eq:rings by $d F$. At the surface $F = F_0$ with and",
            "without the layer, so only the rate and $f$ are left.",
        ),
        text(
            "The layer helps itself only through the creep rate of the whole wall,",
            "$(W \\/ W_0)^n$, which for a thin layer on a thick wall is close to one. The",
            "multiaxial factor cancels.",
        ),
    ]
