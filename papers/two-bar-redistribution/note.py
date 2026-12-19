"""Typeset the two-page note: what the published creep tests on pre-carburised specimens say
about the creep strength of the layer, and the questions that follow.

    python note.py    # writes part-2-note.pdf, and pages/note-NN.png to look at, next to this file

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
PAPER_PAGES = 19
# Part I of the series, in its own repository: page counts as published there.
EARLIER_URL = "https://github.com/jcakstins/creep-lean"
EARLIER_NOTE_PAGES = 5
EARLIER_PAPER_PAGES = 41
STATUS = (
    f"A note on {sources.PART} of the series *{sources.SERIES}*. A hobby project, not peer "
    "reviewed. The calculations, the proofs and this text were produced with Claude, an AI "
    "model made by Anthropic, under my direction, from public papers only: R5, R6 and "
    "internal reports were not available."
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
            "[@eatonmckay2022]. Creep strength needed: as a multiple of the bulk's. The Low "
            "Mn row rests on one as-received test and a borrowed exponent."
        ),
        label="tbl:note",
        markdown=True,
    )


def _body(loaded: sources.Sources) -> list:
    results = loaded.results
    study = results["published_tests"]
    thick = [row for row in study["rows"] if row["layer_share"] > 0.05]
    (thin,) = (row for row in study["rows"] if row["layer_share"] <= 0.05)
    needed = [row["strength_ratio_needed"] for row in thick]
    rates = [row["creep_rate_ratio_needed"] for row in thick]
    earlier = study["earlier_value"]
    deep, shallow, _ = results["graded_layer"]["rows"]
    graded = [shape["reduction"] for shape in deep["by_shape"].values()]
    graded_thin = [shape["reduction"] for shape in shallow["by_shape"].values()]
    published = [
        row
        for row in results["cases"]["rows"]
        if row["strength_ratio"] > earlier["strength_ratio"] + 1e-9
    ]
    over = [100 * row["layer_over_strain"] for row in published]
    averaged = list(results["uniform_or_graded"]["rows"][0]["by_shape"].values())

    def ratios(kind: str) -> str:
        values = [float(sig(shape["creep_rate_ratio"][kind], 2)) for shape in averaged]
        return f"{min(values):.0f} to {max(values):.0f}"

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
            "**One test with a thin layer falls well outside the model.** "
            f"A layer of {1000 * thin['carburised_depth']:.0f} µm, "
            f"{100 * thin['layer_share']:.1f} % of the section, lowered the creep rate by "
            f"{sig(thin['measured_reduction'], 2)}. In the model that needs a layer "
            f"{sig(thin['strength_ratio_needed'], 2)} times stronger than the bulk, carrying "
            f"about {float(sig(thin['layer_stress_needed'], 2)):.0f} MPa, where its proof "
            f"stress is {study['layer_proof_stress']:.0f} MPa. It is one test, with no aged "
            "but uncarburised control that I could find, so I read no more into it.",
            "**A uniform layer with average properties gives the creep rate of the "
            "specimen exactly, but only with one average, and never the stress in the "
            "layer.** Proved for Norton creep with one exponent: a uniform layer with the "
            "area mean of the creep strength has the steady creep rate and load share of "
            "the graded layer. The mean creep coefficient always gives a weaker layer, the "
            "mean rate reduction a stronger one. For the deeper layer graded as its "
            "hardness, the three averages give creep-rate ratios of "
            f"{ratios('mean_coefficient')}, {ratios('mean_strength')} and "
            f"{ratios('mean_reduction')}, and the stress at the surface is "
            f"{_span([shape['surface_stress_over_uniform'] for shape in averaged], 3)} "
            "times the uniform layer's.",
            "**Before the steady state, the creep strain of each bar stays within a fixed "
            "distance of the steady-state line, at every instant.** For a thin layer that "
            "distance is $a^* approx P (tau - rho) \\/ E$, with $P$ the applied stress, "
            "$tau$ the layer's stress over the bulk's when loading ends and $rho$ the same "
            "ratio in steady creep. "
            "The published values put both near two and allow either sign: "
            f"−{sig(-min(over), 1)} to +{sig(max(over), 1)} % strain.",
        ),
        text(
            "**A check with nothing fitted.** With creep strength proportional to local",
            f"hardness, the reduction comes out at {_span(graded)} for the deeper layer, most",
            f"of what was measured, and at {sig(max(graded_thin), 2)} for the thin layer",
            "(@tbl:note, @fig:note).",
        ),
        text(
            "**How it was done.** In four steps, each resting on the one before. First,",
            f"formal proof: {len(statements)} statements about two and many bars in parallel,",
            "among them the steady state and findings 3 and 4, were proved in the Lean proof",
            "assistant. Second, closed-form solutions, derived by computer algebra and",
            "matching the proofs. Third, numerical integration where no closed form exists:",
            "plastic loading and a layer graded in depth. Fourth, comparison with the",
            "published tests, which gives findings 1 and 2: those are calculations with the",
            "proved formulas, not theorems.",
        ),
        text(
            "**I have high confidence that the mathematics is correct: Lean accepts no step",
            "of a proof on trust. I do not have that confidence in the assumptions the",
            "mathematics starts from. Those need the engineering judgement of someone who",
            "knows the subject.** The assumptions: the layer and the bulk strain together",
            "under uniaxial load; both follow Norton creep with one exponent; the layer is",
            "uniform or graded as its hardness; the minimum creep rate of a test is the steady",
            "state; oxide and cracking are left out. With only public papers to hand, I also",
            "cannot judge how much of this is already known, or how useful it is.",
        ),
        _table(results),
        tb.figure(
            figures.strength_needed(results),
            caption=(
                "Creep strength each test needs of a uniform layer, and the layer's peak hardness."
            ),
            label="fig:note",
        ),
        "**Two questions.**",
        steps(
            "**Which creep strength of the layer is nearer to what assessments use?** "
            "Two sets of data give very different layers: a "
            f"creep-rate ratio of {earlier['creep_rate_ratio']:.0f} from the hollow specimen "
            "behind my thesis value, and "
            f"{float(sig(min(rates), 2)):.0f} to {float(sig(max(rates), 2)):.0f} from these "
            "tests. Averaging does not account for it: both were backed out with a uniform "
            "layer, so by finding 3 both are mean strengths. Is the difference understood? "
            "It sets the sign of $tau - rho$: whether "
            "a layer of low creep ductility sheds load during a dwell or picks it up.",
            "**Is finding 4 already known?** It looks like a special case of the classical "
            "deformation bounds for creep. If it is, I would rather cite the result than "
            "claim it.",
        ),
        "**More, if it is of interest:**",
        bullets(
            (
                f"[{sources.PART}]"
                f"({url}/blob/main/papers/two-bar-redistribution/{sources.PAPER_PDF}) "
                f"({PAPER_PAGES} pages), with proofs and code: "
                f"[{url.removeprefix('https://')}]({url})."
                if url
                else f"The paper behind this note ({PAPER_PAGES} pages), with proofs and "
                "code: on request."
            ),
            f"Part I, elastic follow-up in a dwell ({EARLIER_PAPER_PAGES} pages, "
            f"{EARLIER_NOTE_PAGES}-page note): "
            f"[{EARLIER_URL.removeprefix('https://')}]({EARLIER_URL}).",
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
    problems = build().save(sources.HERE / sources.NOTE_PDF, pages / "note.png")
    if problems:
        raise SystemExit("the layout has problems:\n" + "\n".join(str(p) for p in problems))
    print(f"wrote {sources.HERE / sources.NOTE_PDF} and page images in {pages}")
