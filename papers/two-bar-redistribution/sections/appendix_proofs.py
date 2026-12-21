"""Appendix A: the four other statements of the model, which are known or immediate; the
proof by comparison that the stresses of two bars move one way; and the derivations of the
two parts that are not in Lean."""

from __future__ import annotations

from context import Context
from wording import proof, text


def section(paper: Context) -> list:
    n = paper.numbered
    return [
        "## Appendix A. Other statements of the model, and what is not in Lean {#app:proofs}",
        text(
            "Four more statements of the model are proved in Lean. Each is in the literature",
            "or follows from it in a few lines; they are stated here because @sec:tests uses",
            "them and so that every Lean statement of the development is accounted for",
            "(Appendix B).",
        ),
        n.line(
            "partner",
            """Let two structures differ only in the creep law of bar 1, the second partner
            creeping at least as fast at every stress. Then bar 2 carries at least as much
            stress in the second structure at every instant.""",
        ),
        n.line(
            "norton",
            """Let every bar creep by Norton's law $A_i sigma^n$ with one exponent under a
            tensile load, and call $kappa_i = A_i^(-1\\/n)$ the *creep strength* of bar $i$.
            (i) The steady state is $sigma_i^* = P kappa_i \\/ sum_j phi_j kappa_j$ with
            $dot(epsilon)^* = (P \\/ sum_j phi_j kappa_j)^n$; for two bars
            $sigma_2^* = rho thin sigma_1^*$ with $rho = kappa_2 \\/ kappa_1$. This is the known
            solution [@hyde1996, eqs (8) and (9); @boylespence1983, Section 3.2].
            (ii) After elastic loading of two bars, bar 2 starts at or above its
            steady-state stress if and only if $rho <= E_2 \\/ E_1$; with equality nothing
            redistributes.
            (iii) Close to the steady state the stresses of two bars approach it as
            $e^(-t\\/tau)$ with $dot(epsilon)^* tau = (phi_1 \\/ E_2 + phi_2 \\/ E_1) thin
            sigma_1^* sigma_2^* \\/ (n P)$: for a thin layer the redistribution takes about
            the time in which steady creep accumulates $1\\/n$ of the layer's elastic
            strain. Part (iii) was not found in the sources read; it is derived by
            computer algebra, below.""",
        ),
        n.line(
            "displacement",
            """Let $P = 0$, let both bars creep by Norton's law with one exponent $n > 1$, and
            let bar 2 start in tension. Then the stress of bar 2 is the closed-form
            relaxation of a single point with follow-up factor $Z$ and the creep coefficient
            $A_"eff" = A_2 + A_1 (phi_2 \\/ phi_1)^n$, and with the ductility
            $epsilon_f = C dot(epsilon)^(n_1) sigma^(-m_1)$ its creep damage is
            $(A_2 \\/ A_"eff")^(1 - n_1)$ times that of the single point. If
            $n (1 - n_1) + m_1 > 0$ that damage falls as $A_1$ rises: a mismatch stress in a
            layer relaxes as if the layer crept faster.""",
        ),
        n.line(
            "uniform-equivalent",
            f"""Under the conditions of {n.name("norton")}, replace the slices of a layer, of
            total share $Phi$, by one bar of share $Phi$ with the area mean of the creep
            strength, $overline(kappa) = sum_i phi_i kappa_i \\/ Phi$ over the slices. Then the
            steady creep rate, the stress of every other bar and the load carried by the
            layer are unchanged, and the stress of slice $i$ is
            $kappa_i \\/ overline(kappa)$ times that of the uniform layer. Uniform layers with
            the mean creep coefficient, or with the mean reduction of the creep rate, lie
            either side: $(overline(A))^(-1\\/n) <= overline(kappa) <=
            (overline(1\\/A))^(1\\/n)$, the second for $n >= 1$.""",
        ),
        text(
            f"{n.name('uniform-equivalent')} is immediate from the steady state, which the",
            "layer enters only through $sum_i phi_i kappa_i$. The author's thesis writes the",
            "average stress of a graded bar in this form [@cakstins2020], one uniform",
            "substitute that reproduces the steady deformation rate is the idea of the",
            "reference stress and the reference temperature",
            "[@boylespence1983, Section 6.4], and Hyde, Yehia and Sun note the corresponding",
            "substitution for two bars [@hyde1996]. That a uniform layer is a simplification",
            "is said in [@hughes2019]. What it cannot give is the stress within the layer,",
            "which follows the local strength.",
        ),
        text(
            f"**The proof of {n.name('one-way')} by comparison.** The result is known, but",
            "the theorems of @sec:results rest on it, and the route here is not the energy",
            "argument: the stress is compared with a constant, which is also how the Lean",
            "proof runs. Like the two derivations after it, which are the parts of the paper",
            "that are not in Lean, this account was not itself machine-checked.",
        ),
        proof(
            "The function $h$ of @eq:reduction is non-decreasing, because raising the stress",
            "of bar 2 lowers the stress of bar 1, and $h(sigma_2^*) = 0$. At an instant with",
            "$sigma_2 < sigma_2^*$, $h(sigma_2) <= 0$, so $D^+ sigma_2 >= 0$, and",
            f"{n.name('comparison')} with the constant $sigma_2^*$ gives",
            "$sigma_2 >= sigma_2^*$ throughout. Then $h(sigma_2) >= 0$ and the stress never",
            "increases. The statements for bar 1 follow from equilibrium. If the dwell has no",
            "end, the stress decreases to a limit $L >= sigma_2^*$; if $L > sigma_2^*$ and",
            "$f_2$ is strictly increasing, then $h(sigma_2) >= h(L) > 0$ for all time and the",
            "stress would fall without bound. Exchanging the labels of the bars in @eq:model",
            "gives the same model with $-m$ in place of $m$.",
            head=f"Proof of {n.name('one-way')}.",
        ),
        proof(
            "Linearise $h$ at $sigma_2^*$. For Norton creep",
            "$h'(sigma_2^*) = n dot(epsilon)^* P \\/ (phi_1 sigma_1^* sigma_2^*)$, and",
            "@eq:reduction gives $tau = Z \\/ (E_2 h'(sigma_2^*))$. The computer-algebra",
            "system confirms the expression, and the solver's histories approach the steady",
            "state at this rate.",
            head=f"The time constant of {n.name('norton')}.",
        ),
        proof(
            "With $P = 0$, $sigma_1 = -(phi_2 \\/ phi_1) sigma_2$, and the odd extension of",
            'Norton\'s law gives $h(s) = A_"eff" s^n$; the damage rate of bar 2 is that of a',
            'point with coefficient $A_"eff"$ times $(A_2 \\/ A_"eff")^(1 - n_1)$ at every',
            "stress. These two parts are in Lean. For the last part, let $x$ be the fraction",
            "of its start value to which the stress has relaxed. The derivative of the",
            'damage with respect to $A_"eff"$ has the sign of a function $G(x)$ with',
            "$G(1) = 0$ and $G'(x) = (n(1 - n_1) + m_1) x^(m_1 - n n_1) (1 - x^(n-1)) > 0$, so",
            "$G < 0$ for $x < 1$.",
            head=f"The damage of {n.name('displacement')} falls as the partner creeps faster.",
        ),
    ]
