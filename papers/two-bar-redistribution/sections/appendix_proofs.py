"""Appendix A: the proofs of the supporting results of Section 2, with what each means."""

from __future__ import annotations

from context import Context
from wording import proof, text


def section(paper: Context) -> list:
    n = paper.numbered
    return [
        "## Appendix A. Supporting results and their proofs {#app:proofs}",
        text(
            "The results of @sec:model are known or follow in a few lines. Their proofs are",
            "given here, each with the remarks that the body leaves out. Like the proofs of",
            "@sec:results they are accounts for the reader and were not themselves",
            "machine-checked; Appendix B names the Lean theorem behind each.",
            f"{n.name('comparison')} is proved in the earlier paper [@cakstins2026].",
        ),
        proof(
            "Put $sigma_1 = (P - phi_2 sigma_2) \\/ phi_1$ from equilibrium into the",
            "compatibility condition and collect $sigma_2$: its coefficient is",
            "$1 \\/ E_2 + phi_2 \\/ (phi_1 E_1) = Z \\/ E_2$. Differentiate.",
            head=f"Proof of {n.name('reduction')}.",
        ),
        text(
            "$Z$ is one plus the ratio of the axial stiffness of bar 2 to its partner's. The",
            "partner's creep does not change the factor. It enters through $h$, which is",
            "non-decreasing in $s$, because raising the stress of bar 2 lowers the stress of",
            "bar 1. A thin layer has $Z$ close to one and relaxes almost at fixed strain; the",
            "bulk beside it has a large $Z$ and is almost under load control.",
        ),
        proof(
            "(i) The constant $sigma_2^*$ solves @eq:relax.",
            "At an instant with $sigma_2 < sigma_2^*$, $h(sigma_2) <= h(sigma_2^*) = 0$, so",
            f"$D^+ sigma_2 >= 0$, and {n.name('comparison')} gives $sigma_2 >= sigma_2^*$",
            "throughout. Then $h(sigma_2) >= 0$ and the stress never increases. The statements",
            "for bar 1 follow from equilibrium. (ii) The stress decreases to a limit",
            "$L >= sigma_2^*$. If $L > sigma_2^*$ then $h(sigma_2) >= h(L) > 0$ for all time",
            "and the stress would fall without bound. (iii) is a rearrangement of @eq:model.",
            head=f"Proof of {n.name('one-way')}.",
        ),
        text(
            "Neither stress overshoots, so the largest stress either bar sees in the dwell is",
            "its start value or its steady-state value.",
        ),
        proof(
            "Let $sigma_2$ and $tau_2$ be the two histories and $f_1 <= g_1$ the two laws. At",
            "an instant with $sigma_2 > tau_2$, bar 1 is at the lower stress in the first",
            "structure, so $f_2 (sigma_2) - f_1 (dot.c) >= f_2 (tau_2) - g_1 (dot.c)$ with each",
            f"law at its own stress. Hence $D^+ sigma_2 <= D^+ tau_2$ and {n.name('comparison')}",
            "applies.",
            head=f"Proof of {n.name('partner')}.",
        ),
        text(
            "The comparison is of signed rates: when bar 1 is in compression, a partner that",
            "creeps faster in the usual sense has the lower signed rate and bar 2 then carries",
            "less stress.",
        ),
        proof(
            "(i) Equal rates give $sigma_2 = rho thin sigma_1$; put this into equilibrium.",
            "(ii) Elastic loading gives $sigma_2 (0) \\/ sigma_1 (0) = E_2 \\/ E_1$, the steady",
            "state gives $sigma_2^* \\/ sigma_1^* = rho$, and both pairs satisfy the same",
            "equilibrium equation. (iii) Linearise $h$ at $sigma_2^*$:",
            "$h'(sigma_2^*) = n dot(epsilon)^* P \\/ (phi_1 sigma_1^* sigma_2^*)$ and",
            "$tau = Z \\/ (E_2 h'(sigma_2^*))$.",
            head=f"Proof of {n.name('norton')}.",
        ),
        text(
            "Part (ii) has a consequence that is easy to miss: whether a stiffer, more",
            "creep-resistant layer sheds or gains stress after elastic loading depends on a",
            "comparison of two numbers that are both a little above one, because the exponent",
            "takes the $n$-th root of the creep-rate ratio (@sec:numbers). Part (iii) says",
            "that for a thin layer the redistribution takes about the time in which steady",
            "creep accumulates $1\\/n$ of the layer's elastic strain.",
        ),
        proof(
            "With $P = 0$, $sigma_1 = -(phi_2 \\/ phi_1) sigma_2$ and the odd extension of",
            'Norton\'s law gives $h(s) = A_"eff" s^n$. That is (i). (ii) follows because the',
            'damage rate of bar 2 is that of a point with coefficient $A_"eff"$ times',
            '$(A_2 \\/ A_"eff")^(1-n_1)$ at every stress. (iii) With $x$ the fraction of its',
            "start value to which the stress has relaxed, the derivative of the damage with",
            'respect to $A_"eff"$ has the sign of a function $G(x)$ with $G(1) = 0$ and',
            "$G'(x) = (n(1 - n_1) + m_1) x^(m_1 - n n_1) (1 - x^(n-1)) > 0$, so $G < 0$.",
            head=f"Proof of {n.name('displacement')}.",
        ),
        text(
            "The amount by which the mismatch stress relaxes faster depends on the $n$-th",
            "power of the ratio of the sections. For a thin layer the bulk is too lightly",
            "stressed to creep.",
        ),
        proof("By substitution.", head=f"Proof of {n.name('graded-steady')}."),
        text(
            "The factor $(sum_j phi_j kappa_j \\/ kappa)^n$ is the $n$-th power of the area",
            "mean of the creep strength, relative to the bulk. With $n$ near 10, a mean",
            "strength 6 % above the bulk already lowers the creep rate by a factor of 1.8.",
        ),
    ]
