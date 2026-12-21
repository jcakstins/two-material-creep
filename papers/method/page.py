"""Typeset the page on the method of the series: why assessment simplifications are worth
testing this way, the twelve steps as a figure, and how far each kind of step can be trusted.

    python page.py    # writes method.pdf, and pages/method-NN.png to look at, next to this file

The same text and figure open each paper and the note.
"""

from __future__ import annotations

from pathlib import Path

import tabard as tb
from figure import KIT, method

HERE = Path(__file__).resolve().parent
TITLE = "The method"
SUBTITLE = "Finding where an assessment simplification holds, and where it breaks down"
DATE = "21 December 2026"
AUTHORS = "**Janis Cakstins**"
STATUS = (
    "The procedure behind every paper of the series *Machine-checked creep mechanics*. "
    "A hobby project, not peer reviewed, produced with Claude, an AI model made by "
    "Anthropic, under my direction."
)

WHY = (
    "**Why.** Assessment procedures such as R5 and R6 work because they simplify: a "
    "structure's response becomes a reference stress, the constraint on a relaxing region "
    "one elastic follow-up factor, a hardened surface layer a uniform material or a lower "
    "ductility. Each simplification rests on argument, experience and test. This series asks "
    "of one simplification at a time: under exactly which conditions is it true, and what "
    "happens outside them? Its examples so far come from R5 as publicly described."
)
TOOL = (
    "**Why this way.** That is a mathematical question, and there is now a tool for it. In "
    "Lean a proof is written out step by step and a small, fixed program checks every step. "
    "An AI model writes the proofs; Lean rejects whatever does not follow, and only a proof "
    "it accepts counts, so the model need not be trusted. The same pairing has solved "
    "International Mathematical Olympiad problems (AlphaProof, *Nature*, 2025). The "
    "mathematics of creep assessment is far simpler. What is hard here is stating the "
    "assumptions exactly, which is what the method forces."
)
CAPTION = "The procedure. Dashed lines are returns. A no at step 12 sends the work back to step 2."
TRUST = (
    "**How far to trust each step.** A theorem (steps 7 and 8) holds for the model exactly "
    "as stated, and each statement can be read in the repository in its Lean text. Computer "
    "algebra, solvers and test data (3, 4, 6, 9, 10) can each be wrong: what rests on them is "
    "labelled computed or observed, never proved. Judgement (1, 2, 5, 12) stays with the "
    "engineer. Lean proves the model, not the material: whether a creep law fits the steel, "
    "whether the formal statement means what an engineer would take it to mean, and whether "
    "a result is new are not things it can settle."
)


def build() -> tb.Report:
    report = tb.Report(
        TITLE,
        subtitle=SUBTITLE,
        date=f"Method, {DATE}",
        brand=KIT,
        layout="paper",
        section_numbers=False,
    )
    report.place(authors=AUTHORS, status=STATUS)
    report.add(WHY, TOOL, tb.figure(method(), caption=CAPTION), TRUST)
    return report


if __name__ == "__main__":
    pages = HERE / "pages"
    pages.mkdir(exist_ok=True)
    for stale in pages.glob("method-*.png"):
        stale.unlink()
    problems = build().save(HERE / "method.pdf", pages / "method.png")
    if problems:
        raise SystemExit("the layout has problems:\n" + "\n".join(str(p) for p in problems))
    print(f"wrote {HERE / 'method.pdf'} and page images in {pages}")
