"""Appendix A: the proofs of the supporting results of Section 2."""

from __future__ import annotations

from context import Context
from wording import proof, text


def section(paper: Context) -> list:
    n = paper.numbered
    supporting = ", ".join(n.name(result.key) for result in n.standing("setting"))
    return [
        "## Appendix A. Supporting results and their proofs {#app:proofs}",
        text(
            f"The supporting results of @sec:known ({supporting}) are known for a wall of one",
            "material, or follow in a few lines. Their proofs are given here for",
            "completeness. Like those of @sec:results they are short accounts for the reader;",
            "the machine-checked versions are in Lean (Appendix B).",
        ),
        proof(
            "By @eq:equilibrium, $dif (r^2 sigma_r) \\/ dif r = r (sigma_r + sigma_theta)",
            "= 2 r sigma_z$. Integrate.",
            head=f"Proof of {n.name('closed-ends')}.",
        ),
        proof(
            "$dif (r u) \\/ dif r = r (dif u \\/ dif r + u \\/ r)$, which lies between $-M r$",
            "and $M r$; integrate from $r$ to $b$. Creep is incompressible, so with a fixed",
            "axial strain the sum of the other two strains is an elastic strain, and in the",
            "steady state its rate is zero. The flow rule with no axial creep makes the",
            "equivalent rate $2 \\/ sqrt(3)$ times the hoop rate.",
            head=f"Proof of {n.name('surface-strain')}.",
        ),
        text(
            "A layer on the outer surface therefore has the lowest creep strain rate of the",
            "wall, by $(a \\/ b)^2$ against the bore.",
        ),
        proof(
            f"By {n.name('surface-strain')} the equivalent creep rate is $c^n \\/ r^2$, and",
            "Norton's law gives the stress that produces it. By @eq:equilibrium and",
            "@eq:state, $dif sigma_r \\/ dif r = 2 overline(sigma) \\/ (sqrt(3) r)$; integrate",
            "across the wall. The integral of $s^(-1 - 2 \\/ n)$ over a ring is $w_j$.",
            head=f"Proof of {n.name('steady')}.",
        ),
        text(
            "The reduced stress $overline(sigma) r^(2 \\/ n)$ is $c kappa_j$ in ring $j$. For a",
            "power-law grading the computer algebra confirms that @eq:steady reduces to the",
            "earlier closed form [@cakstins2020].",
        ),
    ]
