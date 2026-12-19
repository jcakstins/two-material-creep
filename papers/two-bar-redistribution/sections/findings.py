"""Section 3: the new results, each with a proof in ordinary mathematics."""

from __future__ import annotations

import tabard as tb

from context import Context
from wording import proof, text


def section(paper: Context) -> list:
    n = paper.numbered
    return [
        "## New results {#sec:results}",
        text(
            "The results of this section were not found in the literature that was searched",
            "(@sec:limits says what was and was not read). Each is machine-checked in Lean;",
            "Appendix B gives the Lean theorem behind each. The proofs printed here are short",
            "accounts for the reader and were not themselves machine-checked.",
        ),
        "### The redistribution allowance {#sec:transient}",
        text(
            "Read the other way, @eq:reduction says that the creep strains of the two bars",
            "differ by exactly the elastic follow-up strain",
            "$Z (sigma_2 (0) - sigma_2 (t)) \\/ E_2$ of the stress change so far. With the",
            f"one-way movement of the stresses ({n.name('one-way')}) that identity bounds both",
            "creep strains.",
        ),
        tb.equation(
            "dot(epsilon)^* t <= c_2 (t) <= dot(epsilon)^* t + a(t), quad "
            "dot(epsilon)^* t - a(t) <= c_1 (t) <= dot(epsilon)^* t, quad "
            "a(t) = Z / E_2 (sigma_2 (0) - sigma_2 (t))",
            label="eq:bound",
        ),
        n.statement(
            "strain-bound",
            """Let $sigma_2 (0) >= sigma_2^*$ and let $dot(epsilon)^* = f_2 (sigma_2^*)$ be the
            steady-state creep rate. Then @eq:bound holds at every instant $t$ of the dwell. In
            particular neither creep strain is ever further from the steady-state line
            $dot(epsilon)^* t$ than $a^* = Z (sigma_2 (0) - sigma_2^*) \\/ E_2$.""",
        ),
        proof(
            f"By {n.name('one-way')}, $sigma_2 >= sigma_2^*$ and $sigma_1 <= sigma_1^*$, so bar",
            "2 creeps at least as fast as $dot(epsilon)^*$ and bar 1 at most as fast. That",
            "gives the outer inequalities. By @eq:reduction, $c_2 - c_1 = a(t)$, which",
            "turns each outer inequality into the inner one for the other bar.",
        ),
        text(
            "The bar that sheds stress creeps more than the steady state says, the bar that",
            "gains stress creeps less, and the two departures add up to exactly $a(t)$. The",
            "bound needs no knowledge of how far the redistribution has gone, of the time it",
            "takes, or of the creep laws beyond the steady-state stress. $a^*$ is called the",
            "*redistribution allowance* below. It is an elastic quantity: the stress the bar",
            "must shed, over its modulus, times its follow-up factor.",
        ),
        text(
            "**More than two bars.** For the bars of @eq:bars, measure the start of each bar",
            "by its *elastic over-strain* $q_i = (sigma_i (0) - sigma_i^*) \\/ E_i$,",
            'and let $q_"max"$ and $q_"min"$ be the largest and the smallest of them. Both sets',
            'of stresses carry the same load, so $q_"max" >= 0 >= q_"min"$.',
        ),
        tb.equation(
            'q_i - q_"max" <= c_i (t) - dot(epsilon)^* t <= q_i - q_"min"',
            label="eq:many",
        ),
        tb.equation(
            '-q_"max" <= epsilon(t) - epsilon(0) - dot(epsilon)^* t <= -q_"min", quad '
            'abs(sigma_i (t) - sigma_i^*) <= E_i (q_"max" - q_"min")',
            label="eq:many-total",
        ),
        n.statement(
            "many-bars",
            """Let every creep law be non-decreasing in stress. Then @eq:many holds for every
            bar at every instant $t$ of the dwell, and so do the two bounds of
            @eq:many-total, on the total strain and on every stress.""",
        ),
        proof(
            "Put $h_i (t) = q_i - c_i (t) + dot(epsilon)^* t$. Subtracting the first of",
            "@eq:bars at time 0 from itself at time $t$ gives",
            "$(sigma_i (t) - sigma_i^*) \\/ E_i = h_i (t) + epsilon(t) - epsilon(0) -",
            "dot(epsilon)^* t$, in which the last three terms are the same for every bar. So",
            "the bar with the largest $h_i$ at an instant is the bar with the largest",
            "over-strain at that instant, which is not negative because both sets of stresses",
            "carry the same load. That bar is at or above its steady-state stress, creeps at",
            "least as fast as $dot(epsilon)^*$, and its $h_i$ does not rise. A finite family of",
            "functions whose largest member never rises stays below its largest start value;",
            'the Lean proof shows this with a slowly rising fence. Hence $h_i <= q_"max"$,',
            'and in the same way $h_i >= q_"min"$, which is @eq:many. For the total strain,',
            "apply the identity to a bar that is at or above its steady-state stress at time",
            "$t$, and then to one that is at or below it. The stress bound follows from the",
            "identity and the two bounds together.",
        ),
        text(
            'For two bars $q_"max" - q_"min"$ is exactly the redistribution allowance $a^*$',
            f"of {n.name('strain-bound')} (checked by computer algebra), so",
            f"{n.name('many-bars')} carries that result to any number of materials: *the",
            "allowance is the spread of the elastic over-strains at the start.* The proof",
            "does not reduce the model to one equation, and it cannot use one-way movement of",
            "the stresses, which fails for three or more bars: the stress of a slice in the",
            "middle can rise and then fall (@sec:graded has an example from the solver). The",
            "bound on the total strain is the one a creep test sees: the measured strain is",
            'never more than $q_"max"$ behind the steady-state line nor more than $-q_"min"$',
            "ahead of it.",
        ),
        "### The single-point equation as a bound {#sec:single}",
        text(
            "The earlier paper studied the relaxation equation with a primary load for one",
            'material point: the stress relaxes towards the stress $sigma_"ss"$ that the',
            "primary load sustains, with a follow-up factor $Z$ [@cakstins2026]. Take that",
            'equation for bar 2 alone, with $sigma_"ss" = sigma_2^*$ and the factor $Z$ of',
            f"{n.name('reduction')}:",
        ),
        tb.equation(
            "D^+ sigma_R = - E_2 / Z (f_2 (sigma_R) - f_2 (sigma_2^*)), quad "
            "sigma_R (0) = sigma_2 (0)",
            label="eq:single",
        ),
        tb.equation(
            "g(sigma_2^*) thin T <= integral_0^T g(sigma_2) dif t <= integral_0^T g(sigma_R) dif t",
            label="eq:integrals",
        ),
        n.statement(
            "upper-bound",
            """Let $sigma_2 (0) >= sigma_2^*$ and let $sigma_R$ solve @eq:single. Then
            $sigma_2 (t) <= sigma_R (t)$ throughout the dwell, whatever the creep law of bar 1,
            and @eq:integrals holds for any $g$ that is non-decreasing in stress between
            $sigma_2^*$ and $sigma_2 (0)$, such as a creep rate or a damage rate.""",
        ),
        proof(
            "At an instant with $sigma_2 > sigma_R$, $f_2 (sigma_2) >= f_2 (sigma_R)$, and",
            f"$f_1 (sigma_1) <= f_1 (sigma_1^*) = f_2 (sigma_2^*)$ by {n.name('one-way')}. So",
            "$h(sigma_2) >= f_2 (sigma_R) - f_2 (sigma_2^*)$, that is,",
            f"$D^+ sigma_2 <= D^+ sigma_R$, and {n.name('comparison')} gives",
            "$sigma_2 <= sigma_R$. The integrals follow from",
            "$sigma_2^* <= sigma_2 <= sigma_R <= sigma_2 (0)$.",
        ),
        text(
            "For the bar that sheds stress, the single-point equation is therefore",
            "conservative for stress, creep strain and damage, and the steady state is",
            "non-conservative. The partner's creep law is needed only to find $sigma_2^*$.",
            "The two inputs that make the single-point equation a bound are worth noting,",
            "because neither is its usual input: the stress it relaxes towards is the",
            "steady-state stress of the two-material structure, which is not the stress from",
            "the primary load in a homogeneous analysis, and the follow-up factor is the",
            "elastic one of the two bars. Nothing of the kind holds for the bar that gains",
            f"stress: its creep strain is bounded by the steady-state line "
            f"({n.name('strain-bound')}).",
        ),
        "### A uniform layer in place of a graded one {#sec:uniform}",
        text(
            "A calculation often replaces a graded layer by one uniform material with average",
            "properties. Which average, and what is lost? Let $L$ be the slices of the layer,",
            "$Phi$ their total share and a bar over a symbol the area mean over the layer, so",
            "that the mean strength and the creep coefficient that goes with it are",
        ),
        tb.equation(
            "overline(kappa) = 1 / Phi sum_(i in L) phi_i kappa_i, quad "
            'A_"eq" = overline(kappa)^(-n), quad Phi = sum_(i in L) phi_i',
            label="eq:equivalent",
        ),
        tb.equation(
            "(overline(A))^(-1\\/n) <= overline(kappa) <= (overline(1\\/A))^(1\\/n)",
            label="eq:bracket",
        ),
        n.statement(
            "uniform-equivalent",
            f"""Under the conditions of {n.name("graded-steady")}, replace the slices of the
            layer by one bar with the share $Phi$ and the coefficient $A_"eq"$ of
            @eq:equivalent. Then (i) the steady-state stress of every other bar, the creep
            rate and the load carried by the layer are unchanged; (ii) in the steady state
            the stress of slice $i$ is $kappa_i \\/ overline(kappa)$ times the stress of the
            uniform layer, and the strongest slice is at or above it.""",
        ),
        proof(
            "The layer enters @eq:graded only through $sum_(i in L) phi_i kappa_i$, which is",
            '$Phi overline(kappa)$, and $A_"eq"^(-1\\/n) = overline(kappa)$: this is (i). In',
            "the steady state every stress is one reference stress times the strength of its",
            "bar, which gives the ratio in (ii). A mean cannot exceed its largest member.",
        ),
        n.statement(
            "other-averages",
            """For any grading of the layer the first inequality of @eq:bracket holds for every
            $n > 0$, and the second for every $n >= 1$: the uniform layer with the mean creep
            coefficient is never stronger than the equivalent layer, and the uniform layer
            with the mean reduction of the creep rate is never weaker.""",
        ),
        proof(
            "The function $x^(-1\\/n)$ is convex for $x > 0$, so by Jensen's inequality the",
            "mean of $A_i^(-1\\/n)$ is at least the same power of the mean of $A_i$. The Lean",
            "proof takes this from the concavity of the logarithm and the convexity of the",
            "exponential. The second inequality is the power-mean inequality for the",
            "$kappa_i$, since $kappa_i^n = 1 \\/ A_i$.",
        ),
        text(
            "So the average that is exact for the steady state is the area mean of the creep",
            "strength, and the uniform layer that carries it reproduces the deformation of",
            "the structure. What it cannot give is the stress inside the layer, which",
            "follows the local strength. The two other averages are natural ones to take: a",
            "mean of the creep coefficient is dominated by the weakest slices, which carry the",
            "least stress, and a mean of the rate reduction by the strongest. For two slices",
            "the computer algebra gives the gap in closed form: with $n = 1$ the mean",
            "strength exceeds the strength from the mean coefficient by a positive multiple",
            "of $(A_1 - A_2)^2$, so the two agree only for a uniform layer. @sec:graded puts",
            "numbers on all three for the published tests.",
        ),
    ]
