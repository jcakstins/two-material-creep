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
            "[@eatonmckay2022]. Creep strength needed: of a uniform layer, as a multiple of "
            "the bulk's. Graded as hardness: three assumed profile shapes. The Low Mn row "
            "rests on one as-received test and a borrowed exponent."
        ),
        label="tbl:note",
        markdown=True,
    )


def _shorter(fig, height: float = 0.36):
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
            "**What I found.** I modelled a carburised creep specimen as two bars strained",
            "together, the layer and the bulk, and set the model against the published",
            "creep tests on pre-carburised Type 316H at 550 °C [@eatonmckay2022].",
        ),
        steps(
            "**In those tests the carburised layer behaves as about twice as strong in creep "
            "as the bulk.** A layer of "
            f"{1000 * thick[0]['carburised_depth']:.0f} µm, "
            f"{100 * thick[0]['layer_share']:.1f} % of the section, lowered the minimum "
            f"creep rate by {_span([r['measured_reduction'] for r in thick])} in "
            f"{count(len(thick))} tests. A uniform layer needs a creep strength of "
            f"{_span(needed, 3)} times the bulk's to do that. Its peak hardness is "
            f"{sig(thick[0]['hardness_ratio'], 2)} times the bulk's and its proof stress "
            f"{sig(study['proof_stress_ratio'], 2)} times. The creep-rate ratio of "
            f"{earlier['creep_rate_ratio']:.0f} that I used in my thesis [@cakstins2020] is a "
            f"strength ratio of {sig(earlier['strength_ratio'], 3)} and predicts a reduction "
            f"of {sig(thick[0]['reduction_with_earlier_ratio'], 2)}, inside the scatter of "
            "the as-received tests.",
            "**One test with a thin layer is not explained by the load the layer carries.** "
            f"A layer of {1000 * thin['carburised_depth']:.0f} µm, "
            f"{100 * thin['layer_share']:.1f} % of the section, lowered the creep rate by "
            f"{sig(thin['measured_reduction'], 2)}. That needs a layer "
            f"{sig(thin['strength_ratio_needed'], 2)} times stronger than the bulk, carrying "
            f"about {float(sig(thin['layer_stress_needed'], 2)):.0f} MPa, where its proof "
            f"stress is {study['layer_proof_stress']:.0f} MPa.",
            "**Before the steady state, the creep strain of each bar stays within a fixed "
            "distance of the steady-state line, at every instant.** For a thin layer that "
            "distance is $a^* approx P (tau - rho) \\/ E$, with $P$ the applied stress, "
            "$tau$ the layer's stress over the bulk's when loading ends and $rho$ the same "
            "ratio in steady creep. The layer starts over-stressed only if $tau > rho$. "
            "The published values put both near two and allow either sign: "
            f"−{sig(-min(over), 1)} to +{sig(max(over), 1)} % strain.",
        ),
        text(
            "**A check with nothing fitted.** With creep strength proportional to local",
            "hardness, the",
            f"reduction comes out at {_span(graded)} for the deeper layer, most of what was",
            f"measured, at {sig(max(graded_thin), 2)} for the thin layer, and at",
            f"{_span([s['reduction'] for s in low_mn['by_shape'].values()])} for a second cast",
            f"where about {sig(min(low_mn['measured_reduction']), 1)} was measured",
            "(@tbl:note, @fig:note).",
        ),
        text(
            "**How it was done.** In four steps, each resting on the one before. First,",
            f"formal proof: {len(statements)} statements about two and many bars in parallel,",
            "among them the steady state and finding 3, were proved in the Lean proof",
            "assistant. Second, closed-form solutions, derived by computer algebra and",
            "matching the proofs. Third, numerical integration of the same equations where no",
            "closed form exists: plastic loading and a layer graded in depth. Fourth,",
            "comparison with the published tests, which gives findings 1 and 2. Those two",
            "are calculations with the proved formulas, not theorems.",
        ),
        text(
            "**I have high confidence that the mathematics is correct: Lean accepts no step",
            "of a proof on trust. I do not have that confidence in the assumptions the",
            "mathematics starts from. Those need the engineering judgement of someone who",
            "knows the subject.** The assumptions are that the layer and the bulk strain",
            "together under uniaxial load, that both follow Norton creep with one exponent,",
            "that the layer is uniform or graded as its hardness, that the minimum creep rate",
            "of a test is the steady state, and that oxide and cracking can be left out. With",
            "only public papers to hand, I also cannot judge how much of this is already",
            "known, or how useful it is.",
        ),
        _table(results),
        tb.figure(
            _shorter(figures.published_tests(results)),
            caption=(
                "Measured reduction of the minimum creep rate against a uniform layer with "
                f"the creep-rate ratio of {earlier['creep_rate_ratio']:.0f}, a layer held at "
                "its proof stress, and a layer graded as its hardness."
            ),
            label="fig:note",
        ),
        "**What I do not know, and would value a view on.**",
        steps(
            f"Is the gap between a creep-rate ratio of {earlier['creep_rate_ratio']:.0f} and "
            "what these tests need a known one? Which is nearer to what is used?",
            "Are there more creep tests with thin carburised layers? One test carries the "
            "most surprising number here.",
            "Is finding 3 a special case of the classical deformation bounds? I could not "
            "read Calladine's or Ainsworth's papers, nor those of Leckie, Martin and Ponter.",
            "Two sources would firm this up and I do not have them: the paper with the "
            "measured hardness profiles (the profile shape is assumed here), and Chevalier "
            "and Dean's paper at SMiRT-23 on carburised layer properties.",
        ),
        "**More, if it is of interest:**",
        bullets(
            (
                f"The paper behind this note ({PAPER_PAGES} pages), with proofs and code, at "
                f"[{url.removeprefix('https://')}]({url}): "
                f"[paper.pdf]({url}/blob/main/papers/two-bar-redistribution/paper.pdf)."
                if url
                else f"The paper behind this note ({PAPER_PAGES} pages), with proofs and "
                "code: on request."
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
