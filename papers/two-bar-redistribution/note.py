"""Typeset the research note on the series: what Parts I to IV claim after the literature
review, the kind of evidence behind each claim, the method, and a link to each paper.

    python note.py    # writes research-note.pdf and pages/note-N.png, next to this file

Like the papers, the note types in no number of Parts II to IV: each comes from the
results.json of the part it belongs to or from the Lean statement list. Part I lives in another
repository, so what is said of it carries no number but its page and statement counts.
"""

from __future__ import annotations

import json
import math
import re
import sys

import tabard as tb

import sources
from wording import bullets, sig, steps, text

# The words and the figure on method are those that open every paper of the series.
sys.path.insert(0, str(sources.HERE.parent / "method"))
import opening

TITLE = "Machine-checked creep mechanics"
SUBTITLE = (
    "A research note: what four short papers on elastic follow-up and carburised "
    "Type 316H claim, and what they do not"
)
DATE = "21 December 2026"
AUTHORS = "**Janis Cakstins**"
# The papers of this repository behind the note: directory, file and page count of each.
PAPERS = (
    (
        "II",
        "Stress redistribution in two-material creep",
        "two-bar-redistribution",
        sources.PAPER_PDF,
        15,
    ),
    (
        "III",
        "Creep damage through a carburised layer",
        "layer-damage",
        "part-3-layer-damage.pdf",
        11,
    ),
    (
        "IV",
        "Creep damage in a carburised cylinder",
        "cylinder-damage",
        "part-4-cylinder-damage.pdf",
        10,
    ),
)
# Part I of the series, in its own repository: counts as published there.
EARLIER_URL = "https://github.com/jcakstins/creep-lean"
EARLIER_PDF = "papers/topic1-elastic-follow-up/part-1-elastic-follow-up.pdf"
EARLIER_TITLE = "Elastic follow-up and creep damage in a dwell"
EARLIER_PAPER_PAGES = 24
EARLIER_STATEMENTS = 66
# The lowest of the published multiaxial ductility factors that Part IV evaluates is stored by
# its study under this key; the highest is the form of Kim et al., evaluated as in its facts.py.
LOWEST_FACTOR = "ductility depends on rate"
STATUS = (
    f"A note on the series *{sources.SERIES}*. A hobby project, not peer reviewed, from "
    "public sources and two internal EDF Energy reports from the author's doctoral work. R5 "
    "and R6 were not available."
)


def _span(values, digits: int = 2) -> str:
    low, high = sig(min(values), digits), sig(max(values), digits)
    return low if low == high else f"{low} to {high}"


def _results_of(directory: str) -> dict:
    path = sources.HERE.parent / directory / "results.json"
    return json.loads(path.read_text(encoding="utf-8"))


def _statements_proved() -> int:
    """How many numbered statements the Lean development of Parts II to IV has. The build
    stops unless every one is proved."""
    listed = (sources.ROOT / "docs" / "statements.md").read_text(encoding="utf-8")
    status = re.findall(r"^### \S+: `\S+` \((proved|\*\*not proved\*\*)\)$", listed, re.MULTILINE)
    assert status and all(s == "proved" for s in status)
    return len(status)


def _body(loaded: sources.Sources) -> list:
    results = loaded.results
    earlier = results["published_tests"]["earlier_value"]
    published = [
        row
        for row in results["cases"]["rows"]
        if row["strength_ratio"] > earlier["strength_ratio"] + 1e-9
    ]
    over = [100 * row["layer_over_strain"] for row in published]

    # Part III: damage through the layer of a test bar.
    damage = _results_of("layer-damage")
    averaged = damage["uniform_layer_damage"]["rows"]
    surface_stress = [v for row in averaged for v in row["surface_over_mean_strength"]]
    surface_damage = [v for row in averaged for v in row["damage_rate_factor"]]
    service = damage["carburised_in_service"]["rows"]
    lag = [100 * row["lag_bound"] for row in service if row["load"] == 240.0]

    # Part IV: a pressurised tube, over the published multiaxial ductility factors.
    tube = _results_of("cylinder-damage")
    cracking = tube["cracking_in_a_tube"]["rows"]
    highest = 1.609 * math.exp(-1.5 * tube["steady_state"]["surface_triaxiality"]) + 0.162
    in_a_tube = [row["hoop_strain"][LOWEST_FACTOR] for row in cracking] + [
        row["strain_over_ductility"] * highest * row["uniaxial_strain"] for row in cracking
    ]

    url = loaded.repository.url
    part_one = (
        f"**Part I.** [{EARLIER_TITLE}]({EARLIER_URL}/blob/main/{EARLIER_PDF}) "
        f"({EARLIER_PAPER_PAGES} pages; results 1 and 4)."
    )
    others = [
        f"**Part {part}.** [{title}]({url}/blob/main/papers/{directory}/{pdf}) "
        f"({pages} pages; {findings})."
        for (part, title, directory, pdf, pages), findings in zip(
            PAPERS, ("result 2", "results 3 and 5", "result 6"), strict=True
        )
    ]
    listed = [part_one, *others]
    return [
        opening.notice(what="note and of the papers behind it"),
        text(
            "**Background.** Assessment procedures for plant at high temperature, R5 among",
            "them, work by simplifying. The constraint on a region whose stress relaxes",
            "becomes one number, the elastic follow-up factor. A carburised surface layer",
            "becomes a uniform material with properties of its own. Each simplification rests",
            "on argument, experience and test. This series takes one simplification at a",
            "time, writes it as an exact mathematical model, and asks two questions: under",
            "which conditions does it hold, and how large is the error outside them?",
        ),
        text(
            "**How the work was done.** An AI model wrote the mathematics, and a proof",
            "assistant called Lean checked it [@demoura2021]. A proof assistant is software",
            "that reads a theorem and its proof in a formal language and verifies every step;",
            "a proof with a gap is rejected. A result marked *proved in Lean* therefore",
            "follows from its stated assumptions, whoever or whatever wrote the proof.",
            "Whether those assumptions describe the steel is a separate question that the",
            "software cannot answer. Each result was also compared with an independent",
            "numerical solution and, where they exist, with published tests. The last",
            "section of this note describes the method.",
        ),
        text(
            "**Where it stands.** There are four papers. Part I treats a relaxation dwell",
            "with elastic follow-up. Parts II to IV treat a carburised layer: as bars in",
            "parallel, as a graded layer on a test bar, and on a pressurised tube. A review",
            "of about thirty sources, two of them internal EDF Energy reports",
            "[@chevalier2014; @chevalier2018], showed that much of the first drafts was",
            "already in the literature, and that material is now cited instead of derived.",
            "The six results below are what was not found in those sources. R5 and R6",
            "themselves were not available, so any of the six may already be known.",
        ),
        text(
            "**Results.** Results 1 and 2 are theorems of the stated model. Result 3 is",
            "proved in one case and observed numerically otherwise. Results 4 to 6 each",
            "depend on a further assumption, which is named. None has been confirmed by",
            "experiment.",
        ),
        steps(
            "**For Norton creep and a power-law ductility, the creep damage of a relaxation "
            "dwell is a reference damage times a single function of the relaxation ratio, "
            "and that function has one maximum** (Part I; proved in Lean). The relaxation "
            "ratio is the stress at the end of the dwell over the stress at its start. The "
            "creep coefficient, the follow-up factor, the start stress and the dwell length "
            "enter only through these two quantities. The maximum gives an upper bound on "
            "the damage of a dwell that does not contain the creep coefficient. The result "
            "assumes one Norton exponent throughout the relaxation and no primary creep. In "
            "the published relaxation tests most of the stress drop is primary creep, so it "
            "describes them in form only.",
            "**For bars in parallel under a constant load, the creep strain of each bar "
            "stays within a fixed distance of its steady-state line at every instant: the "
            "spread of the elastic over-strains at the start** (Part II; proved in Lean). "
            "This holds for any creep law that does not decrease with stress, any starting "
            "stresses and any number of bars; for more than two bars the proof assumes that "
            "a steady state exists. With layer properties inferred from published tests on "
            "carburised specimens, the bound is "
            f"\u2212{sig(-min(over), 1)} to +{sig(max(over), 1)} % strain. The classical "
            "energy theorems [@boylespence1983] bound the deflection of a whole body and "
            "are tighter in some cases. The present bounds are for each bar, in the maximum "
            "norm, and are obtained by ordering the stresses. For two bars the step beyond "
            "known results is small.",
            "**Within the model, a layer that hardens under a held load ends with less "
            "creep strain than the section, by at most the elastic strain of the stress it "
            "gains** (Part III; a short algebraic identity whose condition is proved in "
            "Lean for a layer that hardens at once and was observed in a solver for gradual "
            f"hardening). At 240 MPa the bound is {_span(lag)} % strain. A layer carburised "
            "before loading is not so constrained and can end with more creep strain than "
            "the section. Published tests are on specimens carburised before loading "
            "[@hughes2019]; the result gives the sign of this one difference from a layer "
            "formed under load, and a bound on it. It says nothing about the ductility of "
            "such a layer.",
            "**In the dwell model, which creep law of a scatter band gives the most damage "
            "depends on the form of the ductility** (Part I; proved in Lean, except the "
            "third case and the remark on tests, which are derived by hand from Lean "
            "statements). If the ductility depends on strain rate, the most damaging law "
            "is in general neither the fastest nor the slowest. If it depends on stress "
            "alone, the fastest is the most damaging. If the damage rate depends on stress "
            "alone, the slowest is. Constant-load tests on one cast do not distinguish "
            "these forms, so the first case is a property of the assumed ductility model "
            "and is not established for the material.",
            "**A uniform layer with the mean creep strength of a graded layer has the same "
            "steady creep rate but a lower stress and damage rate at the surface** (Part "
            "III; the inequality proved in Lean, the magnitudes computed). That a uniform "
            "layer is a simplification is known [@hughes2019]; the contribution is an "
            "estimate of its size. If creep strength is proportional to hardness, for which "
            "there is no direct support, the steady-state surface stress of the published "
            f"layers is {_span(surface_stress)} times that of the uniform layer. With, in "
            "addition, a stress-dependent ductility published for another cast, the "
            f"surface damage rate is {_span(surface_damage)} times.",
            "**If a published multiaxial ductility factor applies in the layer, a "
            "carburised tube under internal pressure is predicted to reach a creep damage "
            f"of one through its layer at a hoop creep strain of about {_span(in_a_tube)} "
            "%** (Part IV; a model prediction, untested). In steady creep the stress ratios "
            "at a free surface are fixed whatever the grading of the wall (proved in Lean), "
            "so the range is that of the published factors evaluated. The constants advised "
            "for carburised material [@chevalier2018] give its lower end. The prediction "
            "rests on a uniaxial strain read from mean crack depths in one set of published "
            "tests [@eatonmckay2022], which is not conservative. No test on a pressurised "
            "carburised tube was found.",
        ),
        text(
            "**Already in the literature,** and cited without re-derivation: the steady",
            "state of two materials and of a graded cylinder [@hyde1996; @boylespence1983];",
            "the relaxation equation with primary load and a follow-up factor [@hughes2019];",
            "energy bounds on redistribution [@boylespence1983]; cracking that follows creep",
            "strain and not rate [@hales1994; @chevalier2018]. A ductility profile that an",
            "earlier draft read from crack depths is withdrawn.",
        ),
        text(
            "**Limits.** Every result is for a constant load, whereas the concern with",
            "carburisation in assessment is cyclic [@hughes2019]. Except in result 2, creep",
            "is Norton's law with one exponent. The layers are those of laboratory specimens",
            "carburised before loading. Part III finds cracking insensitive to creep rate,",
            "which is in tension with the rate-dependent ductility assumed in results 1 and",
            "4. The proofs are machine-checked",
            f"({EARLIER_STATEMENTS} statements in Part I, {_statements_proved()} in Parts II",
            "to IV). The assumptions are not, and require specialist review.",
        ),
        "**The papers,** each with its proofs in an appendix and in Lean:",
        bullets(
            *listed,
            f"Proofs and code: [{EARLIER_URL.removeprefix('https://')}]({EARLIER_URL}) and "
            f"[{url.removeprefix('https://')}]({url}).",
        ),
        "## The method",
        opening.TOOL,
        tb.figure(opening.method(), caption=opening.CAPTION),
        opening.TRUST,
    ]


def build() -> tb.Report:
    loaded = sources.load()
    report = tb.Report(
        TITLE,
        subtitle=SUBTITLE,
        date=f"Note, {DATE}",
        brand=sources.KIT,
        layout="paper",
        bibliography=sources.HERE / "refs.bib",
        citation_style="ieee",
        section_numbers=False,
    )
    report.place(authors=AUTHORS, status=STATUS)
    report.add(*_body(loaded))
    report.add(tb.references())
    return report


if __name__ == "__main__":
    pages = sources.HERE / "pages"
    for stale in pages.glob("note-*.png"):
        stale.unlink()
    problems = build().save(sources.HERE / sources.NOTE_PDF, pages / "note.png")
    if problems:
        raise SystemExit("the layout has problems:\n" + "\n".join(str(p) for p in problems))
    print(f"wrote {sources.HERE / sources.NOTE_PDF} and page images in {pages}")
