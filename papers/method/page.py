"""Typeset the page on the method of the series: why assessment simplifications are worth
testing this way, the twelve steps as a figure, and how far each kind of step can be trusted.

    python page.py    # writes method.pdf, and pages/method-NN.png to look at, next to this file

The same text and figure open each paper and the note.
"""

from __future__ import annotations

from pathlib import Path

import opening
import tabard as tb
from figure import KIT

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


def build() -> tb.Report:
    report = tb.Report(
        TITLE,
        subtitle=SUBTITLE,
        date=f"Method, {DATE}",
        brand=KIT,
        layout="paper",
        bibliography=HERE / "refs.bib",
        citation_style="ieee",
        section_numbers=False,
    )
    report.place(authors=AUTHORS, status=STATUS)
    report.add(*opening.section())
    report.add(tb.references())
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
