"""Appendix A: proofs of the supporting results of Section 2, in ordinary mathematics."""

from __future__ import annotations

from context import Context
from wording import proof, text


def section(paper: Context) -> list:
    n = paper.numbered
    return [
        "## Appendix A. Supporting results and their proofs {#app:proofs}",
        text(
            "These are short accounts for the reader of the statements of @sec:setting. They",
            "were not themselves machine-checked; the Lean theorems behind them are listed",
            "in Appendix B.",
        ),
        proof(
            "Subtract the second relation of @eq:model at the start, where $c_i = 0$, from",
            "the same relation at time $t$.",
            head=f"{n.name('slice-strain')}.",
        ),
        proof(
            f"By {n.name('slice-strain')} and the definition of $q_i$, the left side of",
            "@eq:measured is $abs(sigma_i (t) - sigma_i^*) \\/ E_i$, which is at most $a$ by",
            "@eq:part2.",
            head=f"{n.name('measured')}.",
        ),
        proof(
            "By @eq:part2, $c_i - c_j >= q_i - q_j - a >= -2 a$. So when $c_j >= d_j$,",
            "$c_i >= d_j - 2 a >= d_i$. The time $t_i$ at which slice $i$ reaches unit damage",
            "is bracketed by @eq:part2 rearranged:",
            '$(d_i - q_i + q_"min") \\/ dot(epsilon)^* <= t_i <= '
            '(d_i - q_i + q_"max") \\/ dot(epsilon)^*$.',
            "The strength of the layer enters only through the creep rate of the section.",
            head=f"{n.name('order')}.",
        ),
        proof(
            "In the steady state slice $i$ creeps at $dot(epsilon)^*$ under the stress",
            "$sigma_i^*$, which is proportional to $kappa_i$. Divide the rate by the",
            "ductility. For (ii), the uniform layer with the mean strength has the same",
            "steady creep rate and the stress $sigma_i^* overline(kappa) \\/ kappa_i$",
            "(Part II, the uniform layer that replaces a graded one), and a mean cannot",
            "exceed its largest member.",
            head=f"{n.name('stress-modified')}.",
        ),
        proof(
            "Let $u$ be the radial displacement rate and $dot(epsilon)$ the axial strain rate.",
            "No change of volume is $u' + u \\/ r + dot(epsilon) = 0$, whose solutions are",
            "$- dot(epsilon) r \\/ 2 + C \\/ r$; only $C = 0$ is finite on the axis, so the",
            "radial and hoop strain rates are both $- dot(epsilon) \\/ 2$. The flow rule makes",
            "their difference a positive multiple of $sigma_r - sigma_theta$, so the two",
            "stresses are equal. Equilibrium, $r sigma_r' = sigma_theta - sigma_r$, then gives",
            "a constant radial stress, which is zero because the surface is free. With",
            "$sigma_r = sigma_theta = 0$ the von Mises stress is the axial stress and the",
            "exponent of Spindler's factor vanishes.",
            head=f"{n.name('bar-steady')}.",
        ),
        proof(
            "With $m = E (e_B - e_L)$ the difference of the inelastic strains of core and",
            "layer, the two conditions are $sigma_z - nu sigma_theta = sigma_B + m$ in the",
            "axial direction and $sigma_theta - nu sigma_z = - nu sigma_B - m \\/ 2$ in the",
            "hoop direction. Eliminating $m$ gives @eq:hoop.",
            head=f"{n.name('thin-layer')}.",
        ),
    ]
