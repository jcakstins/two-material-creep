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
        "### The creep strain of a slice {#sec:strain}",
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
        proof(
            "Subtract the second relation of @eq:model at the start, where $c_i = 0$, from",
            "the same relation at time $t$.",
        ),
        n.statement(
            "measured",
            """Let the creep laws be non-decreasing and let a steady state exist for the load.
            Then @eq:measured holds for every slice at every instant: the creep strain of a
            slice differs from the creep strain of the specimen by its start over-strain, to
            within the allowance.""",
        ),
        proof(
            f"By {n.name('slice-strain')} and the definition of $q_i$, the left side of",
            "@eq:measured is $abs(sigma_i (t) - sigma_i^*) \\/ E_i$, which is at most $a$ by",
            "@eq:part2.",
        ),
        text(
            "A creep test on a specimen with a hardened layer therefore records the creep",
            "strain of the layer, surface included, to within $abs(q_i) + a$. Nothing about",
            "the creep strengths of the slices enters beyond that allowance. This is what",
            "lets @sec:cracking read the published creep strains as the creep strains of the",
            "layer.",
        ),
        "### Constant ductility: the order of cracking {#sec:order}",
        tb.equation(
            '(d_i - q_i + q_"min") / dot(epsilon)^* <= t_i <= '
            '(d_i - q_i + q_"max") / dot(epsilon)^*',
            label="eq:time",
        ),
        n.statement(
            "order",
            f"""Under the conditions of {n.name("measured")}, let each slice have a creep
            ductility $d_i$ that does not depend on stress or rate. If $d_i + 2 a <= d_j$,
            then slice $i$ has reached unit damage by the time slice $j$ does.""",
        ),
        proof(
            "By @eq:part2, $c_i - c_j >= q_i - q_j - a >= -2 a$. So when $c_j >= d_j$,",
            "$c_i >= d_j - 2 a >= d_i$.",
        ),
        text(
            "The creep strengths do not appear. A layer that is stronger in creep does not",
            "protect itself: it carries more stress and creeps at the rate of the section all",
            "the same. Its strength enters the time $t_i$ at which slice $i$ reaches unit",
            "damage only through the creep rate of the section, by @eq:time, which is",
            "@eq:part2 rearranged. In a homogeneous section with the same loss of ductility",
            "at the surface, the surface would crack sooner by the factor by which the layer",
            "lowers the creep rate, and no more.",
        ),
        "### Stress-modified ductility in the steady state {#sec:smde}",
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
        proof(
            "In the steady state slice $i$ creeps at $dot(epsilon)^*$ under the stress",
            "$sigma_i^*$, which is proportional to $kappa_i$. Divide the rate by the",
            "ductility. For (ii), the uniform layer with the mean strength has the same",
            "steady creep rate and the stress $sigma_i^* overline(kappa) \\/ kappa_i$",
            "(Theorem 11 of Part II), and a mean cannot exceed its largest member.",
        ),
        text(
            "Here hardness counts twice against the layer. At the common creep rate a",
            "stronger slice carries more stress, and a ductility that falls with stress is",
            "lower there even if the constant $C$ is the same as in the bulk. The uniform",
            "layer of Part II, exact for the creep rate, understates the damage rate where",
            "the layer is strongest.",
        ),
        "### A layer that hardens under load {#sec:hardening}",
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
            "once (its Theorem 3 for two bars, with the bulk as the bar that starts above its",
            "steady-state stress) and is observed in the solver for a layer that hardens",
            "gradually (@sec:service). A specimen carburised before",
            "loading is the other case: its layer is loaded with the bulk, and after plastic",
            "loading of the bulk it can start above its steady-state stress, with $q_L > 0$.",
            "By @eq:measured its creep strain is then above that of the specimen.",
        ),
    ]
