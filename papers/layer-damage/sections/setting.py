"""Section 2: the model and the supporting results, stated without proof. They are known, or
follow in a few lines; their proofs are in Appendix A."""

from __future__ import annotations

import tabard as tb

from context import Context
from wording import text


def section(paper: Context) -> list:
    n = paper.numbered
    return [
        "## Setting: the model and what is known {#sec:setting}",
        text(
            "A section is cut into slices that are joined at their ends: bars in parallel.",
            "Slice $i$ has Young's modulus $E_i$, a share $phi_i$ of the cross-section, stress",
            "$sigma_i$, creep law $f_i$ (creep strain rate as a function of stress,",
            "non-decreasing) and creep strain $c_i$ accumulated since loading. The slices",
            "carry the mean stress $P$ between them and have one total strain $epsilon$:",
        ),
        tb.equation(
            "sum_i phi_i sigma_i = P, quad sigma_i / E_i + c_i + m_i = epsilon, quad "
            "D^+ c_i = f_i (sigma_i), quad c_i (0) = 0",
            label="eq:model",
        ),
        text(
            "$D^+$ is the right derivative. The mismatch strain $m_i$ is whatever slice $i$",
            "carries besides elastic and creep strain when the dwell starts: plastic strain",
            "from loading, thermal expansion. A creep test on the specimen records",
            "$epsilon (t) - epsilon (0)$, its creep strain.",
        ),
        text(
            "Creep damage is ductility exhaustion: the creep strain rate over the creep",
            "ductility, integrated over the dwell. Two forms of the ductility are used. In",
            "the first it is a constant $d_i$ of the slice, so that the damage is",
            "$c_i \\/ d_i$. In the second it is the stress-modified ductility",
            "$C_i dot(epsilon)^(n_1) sigma^(-m_1)$, which rises with creep rate and falls with",
            "stress, in its transition regime without shelves [@spindler2006].",
        ),
        text(
            "A steady state is a set of stresses $sigma_i^*$ that share the load and at",
            "which every slice creeps at one rate $dot(epsilon)^*$. For Norton creep",
            "$A_i sigma^n$ with one exponent, $sigma_i^*$ is proportional to the creep",
            "strength $kappa_i = A_i^(-1\\/n)$ of the slice. Part II defines the elastic",
            "over-strain of a slice at the start of the dwell and proves that every creep",
            "strain and every stress stay within the spread of the over-strains",
            "[@cakstins2026b]:",
        ),
        tb.equation(
            'q_i = (sigma_i (0) - sigma_i^*) / E_i, quad a = q_"max" - q_"min"',
            label="eq:over",
        ),
        tb.equation(
            'q_i - q_"max" <= c_i (t) - dot(epsilon)^* t <= q_i - q_"min", quad '
            "abs(sigma_i (t) - sigma_i^*) <= E_i a",
            label="eq:part2",
        ),
        text(
            "The *allowance* $a$ is known once the loading is known. It is zero if the dwell",
            "starts in the steady state.",
        ),
        "### What follows in a few lines {#sec:known}",
        text(
            "The six statements below are consequences of this model that the rest of the",
            "paper uses. None is deep: each follows in a few lines, and the effect described",
            "by the last two is well known. They are machine-checked in Lean, and their proofs",
            "in ordinary mathematics are in Appendix A.",
        ),
        tb.equation(
            "c_i (t) = epsilon (t) - epsilon (0) - (sigma_i (t) - sigma_i (0)) / E_i",
            label="eq:slice",
        ),
        tb.equation(
            "abs(c_i (t) - (epsilon (t) - epsilon (0)) - q_i) <= a",
            label="eq:measured",
        ),
        n.statement(
            "slice-strain",
            """In the model of @eq:model the creep strain of slice $i$ is given by @eq:slice at
            every instant: the strain the specimen has gained since the start of the dwell,
            plus the elastic strain the slice has shed.""",
        ),
        n.statement(
            "measured",
            """Let the creep laws be non-decreasing and let a steady state exist for the load.
            Then @eq:measured holds for every slice at every instant: the creep strain of a
            slice differs from the creep strain of the specimen by its start over-strain, to
            within the allowance.""",
        ),
        text(
            "A creep test on a specimen with a hardened layer therefore records the creep",
            "strain of the layer, surface included, to within $abs(q_i) + a$. This is what",
            "lets @sec:cracking read the published creep strains as the creep strains of the",
            "layer.",
        ),
        n.statement(
            "order",
            f"""Under the conditions of {n.name("measured")}, let each slice have a creep
            ductility $d_i$ that does not depend on stress or rate. If $d_i + 2 a <= d_j$,
            then slice $i$ has reached unit damage by the time slice $j$ does.""",
        ),
        text(
            "The creep strengths do not appear: a layer that is stronger in creep does not",
            "protect itself, because it creeps at the rate of the section all the same.",
        ),
        tb.equation(
            "dot(D)_i = (dot(epsilon)^*)^(1 - n_1) (sigma_i^*)^(m_1) / C_i, quad "
            "dot(D)_i / dot(D)_j = C_j / C_i (kappa_i / kappa_j)^(m_1)",
            label="eq:smde",
        ),
        n.statement(
            "stress-modified",
            """Let every slice creep by Norton's law with one exponent and have the
            stress-modified ductility $C_i dot(epsilon)^(n_1) sigma^(-m_1)$. In the steady
            state (i) the damage rate $dot(D)_i$ of slice $i$ and its ratio between slices
            are given by @eq:smde; (ii) if the slices of a layer have one constant $C$, the
            damage rate of slice $i$ is $(kappa_i \\/ overline(kappa))^(m_1)$ times that of
            the uniform layer with the mean strength $overline(kappa)$, and for
            $m_1 >= 0$ that factor is at least one in the strongest slice.""",
        ),
        text(
            "The uniform layer of Part II, exact for the creep rate, understates the damage",
            "rate where the layer is strongest. @sec:ductility gives the size.",
        ),
        "### Radial and hoop stress in a round bar {#sec:bar}",
        text(
            "Bars in parallel carry axial stress only. In a round test bar the slices are",
            "rings, which also hold each other sideways. Elastic strain contracts sideways",
            "by Poisson's ratio $nu$ and plastic or creep strain by a half, so rings that",
            "differ in inelastic strain are set against each other and radial and hoop",
            "stresses $sigma_r$, $sigma_theta$ arise. The effect is well known; in the",
            "finite-element analyses of [@cakstins2020] it lowered the triaxiality at the",
            "surface by under 5 % on loading and had gone by the end of the dwell. The two",
            "statements below say why it goes and how large it is before it does.",
        ),
        tb.equation(
            "sigma_theta = - (1 - 2 nu) / (2 - nu) (sigma_z - sigma_B)",
            label="eq:hoop",
        ),
        n.statement(
            "bar-steady",
            """In a solid round bar in tension with no load on its surface, let the strain
            rates be creep rates alone, as in the steady state, with one axial rate over
            the section, no change of volume and the Levy-Mises flow rule. Then the radial
            and hoop stresses are zero at every radius, for any variation of the creep law
            with depth. Every ring is in uniaxial tension: its triaxiality is one third and
            Spindler's multiaxial ductility factor is one.""",
        ),
        n.statement(
            "thin-layer",
            """Let a thin layer and the core it lies on have one modulus and Poisson's ratio,
            and inelastic strains that are axial with a sideways contraction of a half. Let
            the core be in uniaxial tension $sigma_B$, and let the layer, with no radial
            stress, take the axial and hoop strain of the core. Then the hoop stress of the
            layer is given by @eq:hoop, where $sigma_z$ is its axial stress: compressive
            when the layer carries more than the core, by $4 \\/ 17$ of the difference for
            $nu = 0.3$, and zero for $nu = 1 \\/ 2$.""",
        ),
        text(
            "So the steady-state results of Parts II and III stand for a round bar as they",
            f"are. What {n.name('measured')} needs before the steady state is one more term:",
            "the elastic axial strain of a ring is",
            "$(sigma_z - nu (sigma_r + sigma_theta)) \\/ E$, so its creep strain differs from",
            "@eq:slice by $nu (sigma_r + sigma_theta) \\/ E$. @sec:sideways gives the sizes for",
            "the published test bars.",
        ),
    ]
