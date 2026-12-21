"""Typeset the two-bar paper.

    python paper.py    # writes part-2-two-material-creep.pdf and pages/paper-NN.png here

Nothing is computed here. sources.py says where every fact comes from; numbered.py holds the
list of results and ties each to its Lean statements; sections/ holds the text, one module per
section; figures.py and tables.py draw from the stored results. To change a number, change its
source and rebuild.
"""

from __future__ import annotations

import sys

import tabard as tb

import sources
from context import Context
from numbered import Numbered

# The opening on method is the same in every paper of the series.
sys.path.insert(0, str(sources.HERE.parent / "method"))
import opening

from sections import (
    appendix_lean,
    appendix_proofs,
    appendix_tests,
    findings,
    front,
    introduction,
    limits,
    setting,
    statement,
    tests,
)

# In reading order: the model and the three known results that carry the proofs, the three
# theorems with their comparison against the classical energy theorems, the published
# specimens, and the limits. The statement on AI use closes the body, just before the
# references. Appendix A holds the other statements of the model and what is not in Lean,
# Appendix B lists the Lean statements, and Appendix C the published values and the cases.
BODY = (
    front,
    opening,
    introduction,
    setting,
    findings,
    tests,
    limits,
    statement,
)
APPENDICES = (appendix_proofs, appendix_lean, appendix_tests)


def build() -> tb.Report:
    loaded = sources.load()
    paper = Context(loaded, Numbered(loaded.statements))
    report = tb.Report(
        front.TITLE,
        subtitle=front.SUBTITLE,
        date=f"Draft, {front.DATE}",
        brand=sources.KIT,
        layout="paper",
        bibliography=sources.HERE / "refs.bib",
        citation_style="ieee",
        section_numbers=True,
    )
    report.place(authors=front.AUTHORS, status=front.STATUS)
    for part in BODY:
        report.add(*part.section(paper))
    report.add(tb.references())
    for part in APPENDICES:
        report.add(*part.section(paper))
    return report


if __name__ == "__main__":
    pages = sources.HERE / "pages"
    for stale in pages.glob("paper-*.png"):  # a shorter paper must not keep old last pages
        stale.unlink()
    problems = build().save(sources.HERE / sources.PAPER_PDF, pages / "paper.png")
    if problems:
        raise SystemExit("the layout has problems:\n" + "\n".join(str(p) for p in problems))
    print(f"wrote {sources.HERE / sources.PAPER_PDF} and page images in {pages}")
