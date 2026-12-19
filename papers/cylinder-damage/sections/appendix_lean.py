"""Appendix B: which Lean statements stand behind each numbered result, and what the paper
derives without Lean."""

from __future__ import annotations

from context import Context
from numbered import Numbered
from wording import bullets, text


def _entry(n: Numbered, key: str) -> str:
    """One numbered result: its Lean theorems and what is not in Lean."""
    theorems = ", ".join(f"{sid} `{name}`" for sid, name in n.theorem_names(key))
    lean = f"{theorems}." if theorems else "No Lean statement of its own."
    by_hand = n.by_hand(key)
    return f"**{n.name(key)}.** {lean}" + (f" *Note:* {by_hand}" if by_hand else "")


def section(paper: Context) -> list:
    n = paper.numbered
    return [
        "## Appendix B. The Lean statements behind each result {#app:lean}",
        text(
            "The theorems of this part are in the file `lean/TwoMaterialCreep/Cylinder.lean`",
            "of the repository. The equivalent uniform layer is in `Graded.lean` of Part II",
            "[@cakstins2026b] and the damage rate against it in `Damage.lean` of Part III",
            "[@cakstins2026c]; the definitions of creep law and damage are those of Part I",
            "[@cakstins2026]. The Lean statements take the steady-state form of the stress and",
            "the equilibrium equation as hypotheses and do not derive them from a",
            "three-dimensional continuum.",
            "The exact Lean text of every statement, with its hypotheses, is in",
            "`docs/statements.md`, which is generated from the Lean sources together with",
            "Lean's own report of the axioms each theorem depends on. The hypotheses in the",
            "Lean file are the authoritative ones.",
        ),
        bullets(*(_entry(n, result.key) for result in n)),
    ]
