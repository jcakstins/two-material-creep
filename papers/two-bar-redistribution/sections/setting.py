"""Section 2: the model, and the results that are known or follow in a few lines. They are
stated here without proof; Appendix A proves them."""

from __future__ import annotations

import tabard as tb

from context import Context
from wording import text


def section(paper: Context) -> list:
    n = paper.numbered
    return [
        "## Setting: the model and what is known {#sec:model}",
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
            "Steady-state stresses $sigma_i^*$ share the same load, and at them every bar",
            "creeps at one rate $dot(epsilon)^*$.",
        ),
        text(
            f"**What is known.** {n.name('comparison')} to {n.name('graded-steady')} below are",
            "known, or follow from the model in a few lines. They set the scene for",
            "@sec:results and are stated without proof. Appendix A proves each but the first",
            "in ordinary mathematics and says more about what it means; Appendix B gives the",
            "Lean theorem behind each, and all but the parts marked there are machine-checked.",
        ),
        n.statement(
            "comparison",
            """Let $u$ and $v$ be continuous on $[0, T]$ with right derivatives on $[0, T)$.
            If $u(0) <= v(0)$, and $D^+ u(t) <= D^+ v(t)$ at every instant at which
            $u(t) > v(t)$, then $u <= v$ on $[0, T]$.""",
        ),
        text(
            "This is the one tool of the proofs. It is proved in the earlier paper",
            "[@cakstins2026] and needs no Lipschitz condition on the creep laws.",
        ),
        text(
            "Eliminating the stress of bar 1 from @eq:model leaves one equation for bar 2:",
        ),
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
        text(
            "$Z$ is the classical elastic follow-up factor of bar 2 beside an *elastic* bar 1",
            "[@robinson1955; @boylenakamura1987]; the partner's creep enters only through $h$,",
            "the difference of the two creep rates, and a steady-state stress is a zero of",
            "$h$.",
        ),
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
        text(
            "One of the two bars always starts at or above its steady-state stress. That bar",
            "*sheds* stress and the other *gains* it, and neither stress overshoots.",
        ),
        n.statement(
            "partner",
            """Let two structures differ only in the creep law of bar 1, with the second
            partner creeping at least as fast at every stress. Then bar 2 carries at least as
            much stress in the second structure at every instant.""",
        ),
        text(
            "Under a tensile load this is how a creep-resistant layer picks up stress from a",
            "substrate that creeps faster.",
        ),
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
        text(
            "Part (i) is the classical solution [@hyde1996; @cakstins2020], and part (ii) is",
            "elementary once the two stress ratios are set side by side.",
        ),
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
        text(
            "A residual or thermal mismatch stress in a layer therefore relaxes as if the",
            "layer crept faster, and for a thin layer the effect vanishes.",
        ),
        text("For the many bars of @eq:bars with Norton creep, write"),
        tb.equation(
            "sigma_i^* = (P kappa_i) / (sum_j phi_j kappa_j), quad "
            "dot(epsilon)^* = (P / (sum_j phi_j kappa_j))^n, quad kappa_i = A_i^(-1\\/n)",
            label="eq:graded",
        ),
        n.statement(
            "graded-steady",
            """Let every bar of @eq:bars creep by Norton's law $A_i sigma^n$ with one exponent
            $n > 0$, under a tensile load. Then the stresses of @eq:graded share the load, and
            at them every bar creeps at the rate $dot(epsilon)^*$ given there.""",
        ),
        text(
            "$kappa_i$ is the stress that bar $i$ needs for unit creep rate, its *creep",
            "strength*; a section with shares that add to one creeps more slowly than one made",
            "wholly of a bulk material of strength $kappa$ by the factor",
            "$(sum_j phi_j kappa_j \\/ kappa)^n$.",
        ),
    ]
