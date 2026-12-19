"""Typeset the two-page note: what the published creep tests on pre-carburised specimens say
about the creep strength of the layer, and the questions that follow.

    python note.py    # writes note.pdf, and pages/note-NN.png to look at, next to this file

Like the paper, the note types in no number: each comes from results.json or from the Lean
statement list, through sources.py.
"""

from __future__ import annotations

import tabard as tb

import figures
import sources
from wording import bullets, count, sig, steps, text

TITLE = "How strong in creep is a carburised layer?"
SUBTITLE = "A two-page note on published creep tests of pre-carburised Type 316H steel"
DATE = "19 December 2026"
AUTHORS = "**Janis Cakstins**"
PAPER_PAGES = 17
# The earlier project, in its own repository: page and statement counts as published there.
EARLIER_URL = "https://github.com/jcakstins/creep-lean"
EARLIER_NOTE_PAGES = 5
EARLIER_PAPER_PAGES = 41
EARLIER_STATEMENTS = 66
STATUS = (
    "A hobby project, not peer reviewed. The calculations, the machine-checked proofs behind "
    "them and this text were produced with Claude, an AI model made by Anthropic, under my "
    "direction. R5, R6 and internal reports were not available to it; everything here "
    "rests on public papers."
)


def _span(values: list[float], digits: int = 2) -> str:
    low, high = sig(min(values), digits), sig(max(values), digits)
    return low if low == high else f"{low} to {high}"


def _table(results: dict):
    names = ("High Mn, 3000 h at 600 °C", "High Mn, 8000 h at 550 °C", "Low Mn, 3000 h at 600 °C")
    rows = []
    for name, row in zip(names, results["graded_layer"]["rows"], strict=True):
        shapes = row["by_shape"].values()
        rows.append(
            {
                "Cast and treatment": name,
                "Layer depth (µm)": f"{1000 * row['carburised_depth']:.0f}",
                "Peak / bulk hardness": sig(row["hardness_ratio"], 2),
                "Tests": f"{row['tests']}",
                "Measured reduction": _span(row["measured_reduction"]),
                "Uniform layer: creep strength needed": _span(row["uniform_strength_ratio_needed"]),
                "Graded as hardness: reduction": _span([s["reduction"] for s in shapes]),
            }
        )
    return tb.table(
        rows,
        caption=(
            "Reduction of the minimum creep rate at 550 °C by pre-carburisation "
            "[@eatonmckay2022]. Creep strength needed: the layer's stress over the bulk's at "
            "one creep rate, for a uniform layer of the measured depth to explain the "
            "reduction. Graded as hardness: the reduction predicted if creep strength is "
            "proportional to local hardness, with nothing fitted (three profile shapes). The "
            "Low Mn row rests on one as-received test and a borrowed exponent."
        ),
        label="tbl:note",
        markdown=True,
    )


def _shorter(fig, height: float = 0.42):
    """The same figure at `height` times its width, to save space in the note."""
    width = fig.get_size_inches()[0]
    fig.set_size_inches(width, width * height)
    fig.tight_layout()
    return fig


def _body(loaded: sources.Sources) -> list:
    results = loaded.results
    study = results["published_tests"]
    thick = [row for row in study["rows"] if row["layer_share"] > 0.05]
    (thin,) = (row for row in study["rows"] if row["layer_share"] <= 0.05)
    needed = [row["strength_ratio_needed"] for row in thick]
    rates = [row["creep_rate_ratio_needed"] for row in thick]
    specimen = study["specimen_proof_stress"]
    earlier = study["earlier_value"]
    deep, shallow, low_mn = results["graded_layer"]["rows"]
    graded = [shape["reduction"] for shape in deep["by_shape"].values()]
    graded_thin = [shape["reduction"] for shape in shallow["by_shape"].values()]
    published = [
        row
        for row in results["cases"]["rows"]
        if row["strength_ratio"] > earlier["strength_ratio"] + 1e-9
    ]
    over = [100 * row["layer_over_strain"] for row in published]
    statements = loaded.statements
    assert all(statement.proved for statement in statements.values())
    url = loaded.repository.url
    return [
        text(
            "**The observation.** Eaton-Mckay and co-authors crept solid 7 mm specimens of",
            "ex-service Type 316H at 550 °C, as received and after pre-conditioning in",
            "simulated reactor gas [@eatonmckay2022]. With a carburised layer of",
            f"{1000 * thick[0]['carburised_depth']:.0f} µm, which is",
            f"{100 * thick[0]['layer_share']:.1f} % of the section, the minimum creep rate fell",
            f"by factors of {_span([r['measured_reduction'] for r in thick])} in",
            f"{count(len(thick))} tests. With a layer of",
            f"{1000 * thin['carburised_depth']:.0f} µm ({100 * thin['layer_share']:.1f} % of",
            f"the section) it fell by {sig(thin['measured_reduction'], 2)} in one test.",
        ),
        text(
            "**What the layer must do.** In the steady state of two bars in parallel, a",
            "uniform layer lowers the creep rate by $(phi_1 + phi_2 rho)^n$, where $phi_2$ is",
            "the layer's share of the section and $rho$ its creep strength over that of the",
            "bulk. With $n$ near 10 a small share goes a long way. The deeper layer needs",
            f"$rho$ = {_span(needed, 3)}, a creep-rate ratio of",
            f"{float(sig(min(rates), 2)):.0f} to {float(sig(max(rates), 2)):.0f} at one stress.",
            "Three other numbers in the same paper are of that size: the layer's peak hardness",
            f"is {sig(thick[0]['hardness_ratio'], 2)} times the bulk's, its proof stress",
            f"{sig(study['proof_stress_ratio'], 2)} times, and the proof stress of the",
            f"carburised creep specimens implies {sig(specimen['tensile_ratio'], 2)}. So this",
            "layer looks about twice as strong as the bulk in creep, as it is in tension. The",
            f"creep-rate ratio of {earlier['creep_rate_ratio']:.0f} from a single hollow",
            "specimen, which I used in my thesis [@cakstins2020], is a strength ratio of",
            f"{sig(earlier['strength_ratio'], 3)} and would lower the creep rate of these solid",
            f"specimens by only {sig(thick[0]['reduction_with_earlier_ratio'], 2)}, which is",
            "inside the scatter of the as-received tests.",
        ),
        _table(results),
        text(
            "**Graded as its hardness, with nothing fitted.** If the creep strength of the",
            "layer is proportional to its local hardness, the published peak hardness and",
            f"depth give a reduction of {_span(graded)} for the deeper layer: most of what was",
            "measured. The same rule gives",
            f"{sig(max(graded_thin), 2)} for the thin layer, where",
            f"{sig(thin['measured_reduction'], 2)} was measured, and",
            f"{_span([s['reduction'] for s in low_mn['by_shape'].values()])} for the second cast,",
            f"where the reduction was about {sig(min(low_mn['measured_reduction']), 1)}",
            "(@tbl:note). The thin-layer test would need a layer",
            f"{sig(thin['strength_ratio_needed'], 2)} times stronger than the bulk, carrying",
            f"about {float(sig(thin['layer_stress_needed'], 2)):.0f} MPa, where its proof",
            f"stress is {study['layer_proof_stress']:.0f} MPa. Load carried by the layer does",
            "not explain that test.",
        ),
        tb.figure(
            _shorter(figures.published_tests(results)),
            caption=(
                "Measured reduction of the minimum creep rate against a uniform layer with "
                f"the creep-rate ratio of {earlier['creep_rate_ratio']:.0f}, a layer held at "
                "its proof stress, and a layer graded as its hardness."
            ),
            label="fig:note",
        ),
        text(
            "**Why it matters before the steady state.** After plastic loading the layer",
            "carries $tau$ times the stress of the bulk, with $tau$ the ratio of their",
            "tensile strengths; in steady creep it carries $rho$ times. For a thin layer the",
            "creep strain of the layer then differs from the steady-state line by at most",
            "$a^* approx P (tau - rho) \\/ E$, at every instant, however long the",
            "redistribution takes. The layer is over-stressed after loading only if",
            "$tau > rho$. The published values put both near two and allow either sign:",
            f"−{sig(-min(over), 1)} to +{sig(max(over), 1)} % strain over the test conditions.",
            f"The bound is one of {len(statements)} statements about two and many bars in",
            "parallel that were proved in the Lean proof assistant; the steady state itself",
            "is classical.",
        ),
        "**What I do not know, and would value a view on.**",
        steps(
            f"Is the gap between a creep-rate ratio of {earlier['creep_rate_ratio']:.0f} and "
            "the hundreds to thousands that these tests need a known one? Which is nearer "
            "to what is used?",
            "Are there more creep tests with thin carburised layers? One test carries the "
            "most surprising number here.",
            "Is the bound on creep strain a special case of the classical results on "
            "redistribution and deformation bounds? I could not read Calladine's or "
            "Ainsworth's papers on the subject, nor those of Leckie, Martin and Ponter.",
            "Two sources would firm this up and I do not have them: the paper with the "
            "measured hardness profiles (the profile shape is assumed here), and Chevalier "
            "and Dean's paper at SMiRT-23 on carburised layer properties.",
        ),
        "**More, if it is of interest.** Each of these is optional.",
        bullets(
            f"The paper behind this note ({PAPER_PAGES} pages, {len(statements)} "
            "machine-checked statements), with proofs and code: "
            + (
                f"{url}/blob/main/papers/two-bar-redistribution/paper.pdf."
                if url
                else "on request."
            ),
            f"Earlier work in the same project, at [{EARLIER_URL.removeprefix('https://')}]"
            f"({EARLIER_URL}): elastic follow-up and creep damage in a dwell, as a "
            f"{EARLIER_NOTE_PAGES}-page note and a {EARLIER_PAPER_PAGES}-page paper with "
            f"{EARLIER_STATEMENTS} machine-checked statements.",
        ),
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
    problems = build().save(sources.HERE / "note.pdf", pages / "note.png")
    if problems:
        raise SystemExit("the layout has problems:\n" + "\n".join(str(p) for p in problems))
    print(f"wrote {sources.HERE / 'note.pdf'} and page images in {pages}")
