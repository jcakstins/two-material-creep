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
            "Each result below is machine-checked in Lean unless a part is marked otherwise;",
            "Appendix A gives the Lean theorem behind each. The proofs printed here are short",
            "accounts for the reader and were not themselves machine-checked.",
        ),
        "### One equation for the stress {#sec:reduction}",
        tb.equation(
            "sigma_2 (t) = sigma_2 (0) - E_2 / Z (c_2 (t) - c_1 (t)), quad "
            "sigma_2 (0) = E_2 / Z (P / (phi_1 E_1) - m)",
            label="eq:reduction",
        ),
        tb.equation(
            "D^+ sigma_2 = - E_2 / Z thin h(sigma_2), quad "
            "h(s) = f_2 (s) - f_1 ((P - phi_2 s) / phi_1)",
            label="eq:relax",
        ),
        n.statement(
            "reduction",
            """Let $Z = 1 + (phi_2 E_2) \\/ (phi_1 E_1)$. In the model @eq:model the stress of
            bar 2 satisfies @eq:reduction at every instant of the dwell, and it obeys @eq:relax:
            the relaxation equation of the single-point model with modulus $E_2$, follow-up
            factor $Z$ and the creep law $h$.""",
        ),
        proof(
            "Put $sigma_1 = (P - phi_2 sigma_2) \\/ phi_1$ from equilibrium into the",
            "compatibility condition and collect $sigma_2$: its coefficient is",
            "$1 \\/ E_2 + phi_2 \\/ (phi_1 E_1) = Z \\/ E_2$. Differentiate.",
        ),
        text(
            "$Z$ is the elastic follow-up factor that bar 2 would have beside an *elastic*",
            "bar 1: one plus the ratio of its axial stiffness to its partner's. The partner's",
            "creep does not change the factor. It enters through $h$, which is the difference",
            "of the two creep rates and is non-decreasing in $s$, because raising the stress",
            "of bar 2 lowers the stress of bar 1. A steady-state stress is a zero of $h$. A",
            "thin layer has $Z$ close to one and relaxes almost at fixed strain; the bulk",
            "beside it has a large $Z$ and is almost under load control. Read the other way,",
            "@eq:reduction says that the bars' creep strains differ by exactly the elastic",
            "follow-up strain $Z (sigma_2 (0) - sigma_2 (t)) \\/ E_2$ of the stress change so",
            "far. Everything below rests on that identity.",
        ),
        "### Before the steady state {#sec:transient}",
        n.statement(
            "one-way",
            """Let $sigma_2^*$ be a steady-state stress of bar 2 and $sigma_1^*$ the
            corresponding stress of bar 1, and let $sigma_2 (0) >= sigma_2^*$. Then
            (i) $sigma_2$ never increases and stays in $[sigma_2^*, sigma_2 (0)]$, while
            $sigma_1$ never decreases and never exceeds $sigma_1^*$.
            (ii) If the dwell has no end and the creep law of bar 2 is strictly increasing,
            $sigma_2 (t) -> sigma_2^*$.
            (iii) Exchanging the labels of the bars gives the same model with $-m$ in place of
            $m$. If $sigma_2 (0) < sigma_2^*$, then bar 1 starts above its own steady-state
            stress and (i) and (ii) hold with the labels exchanged.""",
        ),
        proof(
            "(i) The constant $sigma_2^*$ solves @eq:relax.",
            "At an instant with $sigma_2 < sigma_2^*$, $h(sigma_2) <= h(sigma_2^*) = 0$, so",
            f"$D^+ sigma_2 >= 0$, and {n.name('comparison')} gives $sigma_2 >= sigma_2^*$",
            "throughout. Then $h(sigma_2) >= 0$ and the stress never increases. The statements",
            "for bar 1 follow from equilibrium. (ii) The stress decreases to a limit",
            "$L >= sigma_2^*$. If $L > sigma_2^*$ then $h(sigma_2) >= h(L) > 0$ for all time",
            "and the stress would fall without bound. (iii) is a rearrangement of @eq:model.",
        ),
        text(
            "One of the two bars always starts at or above its steady-state stress. That bar",
            "*sheds* stress and the other *gains* it. Neither stress overshoots, so the largest",
            "stress either bar sees in the dwell is its start value or its steady-state value.",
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
        n.statement(
            "partner",
            """Let two structures differ only in the creep law of bar 1, with the second
            partner creeping at least as fast at every stress. Then bar 2 carries at least as
            much stress in the second structure at every instant.""",
        ),
        proof(
            "Let $sigma_2$ and $tau_2$ be the two histories and $f_1 <= g_1$ the two laws. At",
            "an instant with $sigma_2 > tau_2$, bar 1 is at the lower stress in the first",
            "structure, so $f_2 (sigma_2) - f_1 (dot.c) >= f_2 (tau_2) - g_1 (dot.c)$ with each",
            f"law at its own stress. Hence $D^+ sigma_2 <= D^+ tau_2$ and {n.name('comparison')}",
            "applies.",
        ),
        text(
            "Under a tensile load this is how a creep-resistant layer picks up stress from a",
            "substrate that creeps faster. The comparison is of signed rates: when bar 1 is in",
            "compression, a partner that creeps faster in the usual sense has the lower signed",
            "rate and bar 2 then carries less stress.",
        ),
        "### Norton creep {#sec:norton}",
        n.statement(
            "norton",
            """Let both bars creep by Norton's law with one exponent, $f_i (sigma) = A_i
            sigma^n$, under a tensile load, and let $rho = (A_1 \\/ A_2)^(1\\/n)$.
            (i) The steady-state stresses are $sigma_1^* = P \\/ (phi_1 + phi_2 rho)$ and
            $sigma_2^* = rho thin sigma_1^*$.
            (ii) After elastic loading, $m = 0$, bar 2 starts at or above its steady-state
            stress if and only if $rho <= E_2 \\/ E_1$. With equality the elastic stresses are
            the steady-state stresses and nothing redistributes.
            (iii) Close to the steady state the stresses approach it as $e^(-t\\/tau)$, and the
            steady creep strain accumulated in one time constant is $dot(epsilon)^* tau =
            (phi_1 \\/ E_2 + phi_2 \\/ E_1) thin sigma_1^* sigma_2^* \\/ (n P)$.""",
        ),
        proof(
            "(i) Equal rates give $sigma_2 = rho thin sigma_1$; put this into equilibrium.",
            "(ii) Elastic loading gives $sigma_2 (0) \\/ sigma_1 (0) = E_2 \\/ E_1$, the steady",
            "state gives $sigma_2^* \\/ sigma_1^* = rho$, and both pairs satisfy the same",
            "equilibrium equation. (iii) Linearise $h$ at $sigma_2^*$:",
            "$h'(sigma_2^*) = n dot(epsilon)^* P \\/ (phi_1 sigma_1^* sigma_2^*)$ and",
            "$tau = Z \\/ (E_2 h'(sigma_2^*))$.",
        ),
        text(
            "Part (i) is the classical solution [@hyde1996; @cakstins2020]. Part (ii) is",
            "elementary once the two stress ratios are set side by side, but it has a",
            "consequence that is easy to miss: whether a stiffer, more creep-resistant layer",
            "sheds or gains stress after elastic loading depends on a comparison of two",
            "numbers that are both a little above one, because the exponent takes the $n$-th",
            "root of the creep-rate ratio (@sec:numbers). Part (iii) says that for",
            "a thin layer the redistribution takes about the time in which steady creep",
            "accumulates $1\\/n$ of the layer's elastic strain.",
        ),
        "### No load: stress from a mismatch alone {#sec:displacement}",
        n.statement(
            "displacement",
            """Let $P = 0$, let both bars creep by Norton's law with one exponent $n > 1$, and
            let bar 2 start in tension.
            (i) The stress of bar 2 is the closed-form relaxation of a single point with
            follow-up factor $Z$ and the creep coefficient
            $A_"eff" = A_2 + A_1 (phi_2 \\/ phi_1)^n$:
            $sigma_2 (t) = (sigma_2 (0)^(1-n) + (n-1) E_2 A_"eff" t \\/ Z)^(-1\\/(n-1))$.
            (ii) With the ductility $epsilon_f = C dot(epsilon)^(n_1) sigma^(-m_1)$ in bar 2,
            the creep damage of bar 2 is $(A_2 \\/ A_"eff")^(1 - n_1)$ times the damage of that
            single point.
            (iii) If $n (1 - n_1) + m_1 > 0$, that damage falls as $A_1$ rises.""",
        ),
        proof(
            "With $P = 0$, $sigma_1 = -(phi_2 \\/ phi_1) sigma_2$ and the odd extension of",
            'Norton\'s law gives $h(s) = A_"eff" s^n$. That is (i). (ii) follows because the',
            'damage rate of bar 2 is that of a point with coefficient $A_"eff"$ times',
            '$(A_2 \\/ A_"eff")^(1-n_1)$ at every stress. (iii) With $x$ the fraction of its',
            "start value to which the stress has relaxed, the derivative of the damage with",
            'respect to $A_"eff"$ has the sign of a function $G(x)$ with $G(1) = 0$ and',
            "$G'(x) = (n(1 - n_1) + m_1) x^(m_1 - n n_1) (1 - x^(n-1)) > 0$, so $G < 0$.",
        ),
        text(
            "A residual or thermal mismatch stress in a layer therefore relaxes as if the",
            "layer crept faster, by an amount that depends on the $n$-th power of the ratio of",
            "the sections. For a thin layer the effect vanishes: the bulk is then too lightly",
            "stressed to creep.",
        ),
        "### More than two bars {#sec:many}",
        text(
            "A layer whose properties vary with depth can be cut into slices, each of them a",
            "bar. Let bars $i = 1, ..., N$ have moduli $E_i$, shares $phi_i$, creep laws $f_i$",
            "and mismatch strains $m_i$. They have one total strain $epsilon(t)$ and carry",
            "the mean stress $P$ between them:",
        ),
        tb.equation(
            "sigma_i / E_i + c_i + m_i = epsilon, quad sum_i phi_i sigma_i = P, quad "
            "D^+ c_i = f_i (sigma_i)",
            label="eq:bars",
        ),
        text(
            "Let $sigma_i^*$ be steady-state stresses for the same load: they share the load,",
            "and at them every bar creeps at one rate $dot(epsilon)^*$. Measure the start of",
            "each bar by its *elastic over-strain* $q_i = (sigma_i (0) - sigma_i^*) \\/ E_i$,",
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
        tb.equation(
            "sigma_i^* = (P kappa_i) / (sum_j phi_j kappa_j), quad "
            "dot(epsilon)^* = (P / (sum_j phi_j kappa_j))^n, quad kappa_i = A_i^(-1\\/n)",
            label="eq:graded",
        ),
        n.statement(
            "graded-steady",
            """Let every bar creep by Norton's law $A_i sigma^n$ with one exponent $n > 0$, under
            a tensile load. Then the stresses of @eq:graded share the load, and at them every
            bar creeps at the rate $dot(epsilon)^*$ given there.""",
        ),
        proof("By substitution."),
        text(
            "$kappa_i$ is the stress that bar $i$ needs for unit creep rate, its creep",
            "strength. If the shares add to one, a section made wholly of a bulk material of",
            "strength $kappa$ creeps at $(P \\/ kappa)^n$, so the sliced section creeps more",
            "slowly by the factor $(sum_j phi_j kappa_j \\/ kappa)^n$: the $n$-th power of the",
            "area mean of the creep strength, relative to the bulk. With $n$ near 10, a mean",
            "strength 6 % above the bulk already lowers the creep rate by a factor of 1.8.",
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
