"""Typeset the paper on creep damage through a carburised layer.

    python paper.py    # writes part-3-layer-damage.pdf and pages/paper-NN.png here

Nothing is computed here. sources.py says where every fact comes from; numbered.py holds the
list of results and ties each to its Lean statements; sections/ holds the text, one module per
section (the model and its supporting statements in setting.py, the two claims in service.py
and uniform.py); tables.py draws from the stored results. To change a number, change its source
and rebuild.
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
    appendix_derivations,
    appendix_lean,
    appendix_tests,
    cracking,
    front,
    introduction,
    limits,
    service,
    setting,
    statement,
    uniform,
)

# In reading order: the two claims and what is known, the model, the two claims in turn, what
# the published crack depths support, and the limits. The statement on AI use closes the
# body, just before the references. Appendix A holds the published test data that the body
# refers to; Appendix B the Lean statements.
BODY = (
    front,
    opening,
    introduction,
    setting,
    service,
    uniform,
    cracking,
    limits,
    statement,
)
APPENDICES = (appendix_tests, appendix_lean, appendix_derivations)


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
