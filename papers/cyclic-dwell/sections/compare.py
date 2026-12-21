"""Section 4: a slice of the layer against the bulk in one strain-controlled dwell."""

from __future__ import annotations

import tabard as tb

import tables
from context import Context
from facts import facts
from wording import proof, sig, text


def section(paper: Context) -> list:
    n = paper.numbered
    f = facts(paper)
    return [
        "## The layer against the bulk in one dwell {#sec:compare}",
        text(
            "Take $Z = 1$. A slice $L$ of the layer and the bulk $B$ then relax",
            f"independently ({n.name('slice-rate')}), from the start-of-dwell stresses",
            "$sigma_(0 L)$ and $sigma_(0 B)$. The bulk creeps by Norton's law",
            "$A sigma^n$ and the slice $k$ times more slowly at the same stress.",
        ),
        tb.equation("(sigma_(0 L) / sigma_(0 B))^n >= k", label="eq:criterion"),
        n.statement(
            "more",
            """If @eq:criterion holds, the creep rate of the slice is at least that of the
            bulk at every instant, and so is its creep strain, for every dwell length. The
            same holds for any two monotone creep laws $f_L$ and $f_B$ and a factor $q$ with
            $f_B (s) <= f_L (q s)$ and $E_L f_L (q s) <= q E_B f_B (s)$ for tensile $s$, if
            the slice starts at least $q$ times higher.""",
        ),
        proof(
            "Put $q = k^(1 \\/ n)$, the stress ratio at which the two creep rates are equal.",
            "The slice starts at or above $q sigma_(0 B)$. If its stress came down to",
            "$q sigma_B$, the two would be creeping at the same rate, and $q sigma_B$ would",
            "be falling $q$ times as fast as the stress of the slice. The slice therefore",
            "stays at or above $q sigma_B$, and its creep rate is never below the bulk's.",
        ),
        n.statement(
            "less",
            """If the slice is at least as stiff as the bulk, creeps no faster at the same
            tensile stress, and starts its dwell no higher, its creep strain is at most that
            of the bulk for every dwell length.""",
        ),
        proof(
            "Suppose the slice were ahead in creep strain at some instant. It would then",
            "have dropped further from a start that was no higher, so its stress would be",
            "below the bulk's and its creep rate no higher. It cannot get ahead.",
        ),
        tb.equation(
            "t_r = (k^((n - 1) / n) sigma_(0 L)^(1 - n) - sigma_(0 B)^(1 - n)) / "
            "((n - 1) E A (1 - k^(-1 / n)))",
            label="eq:crossover",
        ),
        text(
            "**Between the two.** A slice that starts between one and $k^(1 \\/ n)$ times",
            "the bulk's stress creeps more slowly than the bulk at first. It relaxes more",
            "slowly too, and at the time $t_r$ of @eq:crossover its creep rate overtakes the",
            "bulk's (computer algebra; equal moduli). Its creep strain overtakes later, or",
            "not within the dwell. This is the crossover that the numerical study of",
            "[@chevalier2018] reports.",
        ),
        n.statement(
            "scaled",
            """Let the yield stress and the creep strength of a slice both be $h >= 1$ times
            those of the bulk, and let both start a dwell at yield. Then the stress of the
            slice at time $t$ is $h$ times that of the bulk at time $t \\/ h$, and its
            creep strain is between one and $h$ times that of the bulk.""",
        ),
        proof(
            "Substitute $h sigma (t \\/ h)$ into the relaxation equation of the slice. The",
            f"lower bound is {n.name('more')} with $q = h$. The upper bound holds because the",
            "bulk has relaxed further at $t$ than at $t \\/ h$.",
        ),
        text(
            "**For a carburised layer.** The layer of Type 316H is reported to creep about",
            f"{f.rate_factor:.0f} times more slowly than the bulk [@cakstins2020; @chevalier2018].",
            "With the",
            f"exponent $n = {sig(f.exponent, 2)}$ of the cast of Part III that is a creep",
            f"strength only {sig(f.strength_ratio, 3)} times the bulk's, while the proof",
            f"stress of the layer is {sig(f.surface_yield, 2)} times the bulk's",
            "[@eatonmckay2022]. A layer loaded to its yield stress is far above the",
            "threshold of @eq:criterion, and @tbl:dwell shows what that costs: many times",
            "the creep strain of the bulk in a short dwell, falling towards the ratio of the",
            "start stresses in a long one. The yield stress of the layer exceeds its creep",
            "strength by a wide margin, so what decides the outcome is the stress at which",
            "the layer starts its dwell. Section 5 finds that stress.",
        ),
        tables.one_dwell(f),
    ]
