"""Section 3: the results, each with a proof in ordinary mathematics."""

from __future__ import annotations

import tabard as tb

from context import Context
from wording import proof, text


def section(paper: Context) -> list:
    n = paper.numbered
    return [
        "## Results {#sec:results}",
        text(
            "Each result is machine-checked in Lean unless marked otherwise; Appendix A gives",
            "the Lean theorem behind each. The proofs printed here are short accounts for the",
            "reader and were not themselves machine-checked.",
        ),
        "### Closed ends {#sec:ends}",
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
        proof(
            "By @eq:equilibrium, $dif (r^2 sigma_r) \\/ dif r = r (sigma_r + sigma_theta)",
            "= 2 r sigma_z$. Integrate.",
        ),
        text(
            "The steady state with no axial creep is therefore the steady state of a",
            "closed-ended tube, with a layer as without one, and nothing further need be",
            "said about the ends.",
        ),
        "### The strain at any depth {#sec:kinematics}",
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
        proof(
            "$dif (r u) \\/ dif r = r (dif u \\/ dif r + u \\/ r)$, which lies between $-M r$",
            "and $M r$; integrate from $r$ to $b$. Creep is incompressible, so with a fixed",
            "axial strain the sum of the other two strains is an elastic strain, and in the",
            "steady state its rate is zero. The flow rule with no axial creep makes the",
            "equivalent rate $2 \\/ sqrt(3)$ times the hoop rate.",
        ),
        text(
            "This is the counterpart of the strain result of Part III. There every slice had",
            "the creep strain of the specimen. Here every depth has the creep strain rate",
            "that the diameter records, times a factor of geometry alone. A layer on the",
            "outer surface has the lowest creep strain rate of the wall, by $(a \\/ b)^2$",
            "against the bore, and its strength does not enter.",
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
            "The stress state at a point of the wall, as a multiaxial ductility rule sees it,",
            "is the one ratio $sigma_r \\/ overline(sigma)$. At a free surface that ratio is",
            "zero. The triaxiality there is $1 \\/ sqrt(3)$ and the factor is $F_0$, which",
            "depends on $p$ and $q$ and on nothing else: not on the wall thickness, the creep",
            "exponent, or the presence or the strength of a layer. With the pressure inside,",
            "the radial stress is compressive through the wall, so the free outer surface has",
            "the lowest ductility factor of the wall.",
        ),
        "### The steady state of a graded wall {#sec:steady}",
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
        proof(
            f"By {n.name('surface-strain')} the equivalent creep rate is $c^n \\/ r^2$, and",
            "Norton's law gives the stress that produces it. By @eq:equilibrium and",
            "@eq:state, $dif sigma_r \\/ dif r = 2 overline(sigma) \\/ (sqrt(3) r)$; integrate",
            "across the wall. The integral of $s^(-1 - 2 \\/ n)$ over a ring is $w_j$.",
        ),
        text(
            "The reduced stress $overline(sigma) r^(2 \\/ n)$ is $c kappa_j$ in ring $j$, and",
            "the rings share the pressure difference in proportion to $w_j kappa_j$. That is",
            "the steady state of bars in parallel with shares $w_j$ and strengths $kappa_j$",
            "(Part II). For a power-law grading @eq:steady reduces to the earlier closed form",
            "[@cakstins2020], which the computer algebra confirms. In a thin wall the shares",
            "tend to the thicknesses of the rings.",
        ),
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
            "through $W$ alone. The rest is Theorem 11 of Part II and Proposition 4 of Part",
            "III with the shares $w_j$.",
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
            "The radial stress at $r$ is minus the integral of $2 overline(sigma) \\/ (sqrt(3)",
            "s)$ from $r$ to $b$, and by @eq:steady $overline(sigma) (s)$ there is at least",
            "$c kappa (r) s^(-2 \\/ n)$.",
        ),
        text(
            "The right side of @eq:layer is the value in a wall with no layer at all: it does",
            "not contain the strength. A uniform outer layer therefore has exactly the",
            "triaxiality of the plain wall at every depth within itself, whatever its",
            "strength, and a layer that hardens towards the surface has less. By",
            f"{n.name('stress-state')} the ductility factor in the layer is then at or above",
            "that of the plain wall at the same depth. For a thin layer both differ little",
            "from the surface values: the right side of @eq:layer is about",
            "$-2 x \\/ (sqrt(3) b)$ at a depth $x$.",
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
