"""Section 2: the model, the two forms of ductility, and what is used from Part II."""

from __future__ import annotations

import tabard as tb

from context import Context
from wording import text


def section(paper: Context) -> list:
    return [
        "## The model {#sec:model}",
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
            "over-strain of a slice at the start of the dwell and proves, as its Theorem 9,",
            "that every creep strain and every stress stay within the spread of the",
            "over-strains [@cakstins2026b]:",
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
    ]
