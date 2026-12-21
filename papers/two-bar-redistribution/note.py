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
        16,
    ),
    (
        "III",
        "Creep damage through a carburised layer",
        "layer-damage",
        "part-3-layer-damage.pdf",
        12,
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
EARLIER_PAPER_PAGES = 25
EARLIER_STATEMENTS = 66
# The lowest of the published multiaxial ductility factors that Part IV evaluates is stored by
# its study under this key; the highest is the form of Kim et al., evaluated as in its facts.py.
LOWEST_FACTOR = "ductility depends on rate"
# The assumptions that the notice under the title asks a specialist to review, by finding.
REVIEW = (
    "**The creep rate depends on stress alone** (all findings), and is Norton's law with "
    "one exponent in findings 1, 4 and 5. Primary creep, which carries most of the stress "
    "drop in published relaxation tests, is left out.",
    "**Ductility is a power of strain rate, with one constant for fast and slow casts** "
    "(findings 1 and 4), and its lower shelf at 550 °C is not measured.",
    "**The creep strength of a carburised layer follows its hardness** (finding 5). "
    "There is no direct support for it.",
    "**The strain at which a layer cracks** is read from mean crack depths in one set of "
    "published tests, and the multiaxial ductility factor is a choice among published "
    "forms that differ by nearly a factor of two (finding 6).",
    "**Constant load, laboratory layers** (all findings). No cycle is treated, and the "
    "layers are those of specimens carburised before loading.",
)
STATUS = (
    f"A note on the series *{sources.SERIES}*. A hobby project, not peer reviewed, produced "
    "with Claude, an AI model made by Anthropic, under my direction, from public sources and "
    "two internal EDF Energy reports from my PhD. R5 and R6 were not available."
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
        f"({EARLIER_PAPER_PAGES} pages; findings 1 and 4)."
    )
    others = [
        f"**Part {part}.** [{title}]({url}/blob/main/papers/{directory}/{pdf}) "
        f"({pages} pages; {findings})."
        for (part, title, directory, pdf, pages), findings in zip(
            PAPERS, ("finding 2", "findings 3 and 5", "finding 6"), strict=True
        )
    ]
    listed = [part_one, *others]
    return [
        opening.notice(REVIEW, what="note and of the papers behind it"),
        text(
            "**What this is.** Assessment procedures simplify: one follow-up factor for the",
            "constraint on a relaxing region, a uniform layer for a carburised surface. Each",
            "paper of the series takes one such simplification, states it as mathematics,",
            "proves in the Lean proof assistant where it holds, and tests the result against",
            "an independent solver and published tests (the method is at the end of this",
            "note). A",
            "review of about thirty sources, two of them internal EDF Energy reports",
            "[@chevalier2014; @chevalier2018], then showed that much of what the first drafts",
            "presented is already in the literature. The papers now cite that material and",
            "do not re-derive it. What is left is below. *New* means not found in the sources",
            "I could read, so any of it may already be known.",
        ),
        "**Findings.** I would defend 1 to 3. Findings 4 to 6 each rest on an assumption.",
        steps(
            "**Dwell damage against elastic follow-up has a master curve with a peak** "
            "(Part I; proved in Lean). For Norton creep and a ductility that falls as a "
            "power of strain rate, the creep damage of a dwell, as a function of the "
            "follow-up factor and the dwell length, collapses onto one curve. The curve has "
            "a maximum, which bounds the damage of any dwell without reference to the creep "
            "coefficient. It holds for one Norton exponent over the relaxation.",
            "**During redistribution, every bar stays within one elastic strain of the "
            "steady-state line, at every instant** (Part II; proved in Lean). For bars in "
            "parallel, or the slices of a graded layer, the creep strain of each is within "
            "the spread of the elastic over-strains at the start, for any creep law that "
            "does not decrease with stress, any starting stress and any number of bars. For "
            "the published carburised specimens that is "
            f"\u2212{sig(-min(over), 1)} to +{sig(max(over), 1)} % strain. The classical "
            "energy theorems [@boylespence1983] bound the deflection of a whole body and "
            "are tighter in some cases; these bounds are for each bar, in the maximum norm, "
            "and come from ordering the stresses, a different route.",
            "**A layer that forms under load lags the section; a pre-carburised specimen "
            "need not** (Part III; a few lines of algebra, its condition proved in Lean for "
            "a layer hardened at once and observed in a solver otherwise). A layer that "
            "hardens under a held load ends with less creep strain than the section, by at "
            f"most the elastic strain of the stress it gains: {_span(lag)} % at 240 MPa. "
            "Tests are on specimens carburised first and loaded afterwards [@hughes2019]; "
            "this gives the sign and a bound for the difference from plant.",
            "**Which creep law is the conservative one depends on the ductility model** "
            "(Part I; proved in Lean, two cases by hand from Lean statements). If ductility "
            "depends on strain rate, neither the fastest nor the slowest relaxation is "
            "always the most damaging. If it depends on stress alone, the fastest is the "
            "worst; if the damage rate depends on stress alone, the slowest is. Tests on "
            "one cast at constant load cannot tell the cases apart, so the first is a "
            "property of the ductility model and not of the steel.",
            "**A uniform layer gives the right creep rate and understates the surface** "
            "(Part III; computed). That a uniform layer is a simplification is known "
            "[@hughes2019]; this is its size. If creep strength follows hardness, which is "
            "an assumption without direct support, the stress at the surface is "
            f"{_span(surface_stress)} times the uniform layer's and the damage rate there "
            f"{_span(surface_damage)} times.",
            "**A carburised tube under pressure should crack through its layer at a hoop "
            f"creep strain of about {_span(in_a_tube)} %** (Part IV; a prediction, "
            "untested). At a free surface the stress ratios are fixed whatever the grading "
            "of the wall, so the range is that of the published multiaxial ductility "
            "factors; the factor advised for carburised material [@chevalier2018] gives "
            "the bottom of it. It rests on the uniaxial cracking strain of the layer read "
            "from mean crack depths [@eatonmckay2022], which is not conservative.",
        ),
        text(
            "**What turned out to be known,** and is now cited in a line: the steady state",
            "of two materials and of a graded cylinder [@hyde1996; @boylespence1983]; the",
            "relaxation equation with primary load and a follow-up factor [@hughes2019];",
            "energy bounds on redistribution [@boylespence1983]; cracking that follows creep",
            "strain and not rate [@hales1994; @chevalier2018]. A ductility profile that an",
            "earlier draft read from crack depths is withdrawn.",
        ),
        text(
            "**Limits.** Every result is for a constant load, while the concern with",
            "carburisation in assessment is cyclic [@hughes2019]. Creep is Norton's law with",
            "one exponent. The layers are those of pre-carburised laboratory specimens. Part",
            "III finds cracking insensitive to rate, which sits badly with finding 4. The",
            "mathematics is machine-checked",
            f"({EARLIER_STATEMENTS} statements in Part I, {_statements_proved()} in Parts II",
            "to IV); the assumptions it starts from are not, and need the judgement of",
            "someone who knows the subject.",
        ),
        "**The papers,** each with its proofs in an appendix and in Lean:",
        bullets(
            *listed,
            f"Proofs and code: [{EARLIER_URL.removeprefix('https://')}]({EARLIER_URL}) and "
            f"[{url.removeprefix('https://')}]({url}).",
        ),
        "## The method",
        opening.LEAN,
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
