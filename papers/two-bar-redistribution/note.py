"""Typeset the two-page note on Parts II to IV: what a model of layers that strain together
finds about creep and creep damage in a carburised layer, set against the published tests.

    python note.py    # writes part-2-note.pdf, and pages/note-NN.png to look at, next to this file

Like the papers, the note types in no number: each comes from the results.json of the part it
belongs to or from the Lean statement list.
"""

from __future__ import annotations

import json
import re

import tabard as tb

import figures
import sources
from wording import bullets, count, sig, steps, text

TITLE = "Creep and creep damage in a carburised layer"
SUBTITLE = "A two-page note on published tests of pre-carburised Type 316H steel"
DATE = "19 December 2026"
AUTHORS = "**Janis Cakstins**"
PARTS = "Parts II to IV"
# The papers behind the note: directory, file and page count of each.
PAPERS = (
    ("Part II", "two-bar-redistribution", sources.PAPER_PDF, 19),
    ("Part III", "layer-damage", "part-3-layer-damage.pdf", 12),
    ("Part IV", "cylinder-damage", "part-4-cylinder-damage.pdf", 12),
)
# Part I of the series, in its own repository: page counts as published there.
EARLIER_URL = "https://github.com/jcakstins/creep-lean"
EARLIER_NOTE_PAGES = 5
EARLIER_PAPER_PAGES = 40
# The constants of Spindler's factor that go with a ductility that does not depend on rate.
RATE_FREE = "ductility does not depend on rate"
STATUS = (
    f"A note on {PARTS} of the series *{sources.SERIES}*. A hobby project, not peer "
    "reviewed. The calculations, the proofs and this text were produced with Claude, an AI "
    "model made by Anthropic, under my direction, from public papers only: R5, R6 and "
    "internal reports were not available."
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
    status = re.findall(r"^### \S+: `\S+` \((proved|\*\*not proved\*\*)\)$", listed, re.M)
    assert status and all(s == "proved" for s in status)
    return len(status)


def _body(loaded: sources.Sources) -> list:
    results = loaded.results
    study = results["published_tests"]
    thick = [row for row in study["rows"] if row["layer_share"] > 0.05]
    (thin,) = (row for row in study["rows"] if row["layer_share"] <= 0.05)
    needed = [row["strength_ratio_needed"] for row in thick]
    rates = [row["creep_rate_ratio_needed"] for row in thick]
    earlier = study["earlier_value"]
    deep = results["graded_layer"]["rows"][0]
    graded = [shape["reduction"] for shape in deep["by_shape"].values()]
    published = [
        row
        for row in results["cases"]["rows"]
        if row["strength_ratio"] > earlier["strength_ratio"] + 1e-9
    ]
    over = [100 * row["layer_over_strain"] for row in published]

    # Part III: damage through the layer of a test bar.
    damage = _results_of("layer-damage")
    cracking = damage["cracking_against_strain"]["rows"]
    pairs = [pair for row in cracking for pair in row["same_strain_pairs"]]
    full = [row for row in cracking if len(row["tests"]) >= 6]
    averaged = damage["uniform_layer_damage"]["rows"]
    surface_stress = [v for row in averaged for v in row["surface_over_mean_strength"]]
    surface_damage = [v for row in averaged for v in row["damage_rate_factor"]]
    service = damage["carburised_in_service"]["rows"]
    lag = [100 * row["lag_bound"] for row in service if row["load"] == 240.0]
    sideways = [c for row in damage["sideways_stress"]["rows"] for c in row["cases"].values()]
    counted = [d["surface"] for case in sideways for d in case["damage_over_uniaxial"].values()]

    # Part IV: a pressurised tube.
    tube = _results_of("cylinder-damage")
    in_a_tube = [row["hoop_strain"][RATE_FREE] for row in tube["cracking_in_a_tube"]["rows"]]

    url = loaded.repository.url
    papers = ", ".join(
        f"[{part}]({url}/blob/main/papers/{directory}/{pdf}) ({pages} pages)"
        for part, directory, pdf, pages in PAPERS
    )
    return [
        text(
            "**What I found.** I modelled a carburised section as slices that strain",
            "together, first as a test bar and then as a pressurised tube, and set the model",
            "against the published creep tests on pre-carburised Type 316H at 550 °C",
            "[@eatonmckay2022], including those that were interrupted and sectioned.",
        ),
        steps(
            "**In those tests the carburised layer behaves as about twice as strong in creep "
            "as the bulk.** A layer of "
            f"{1000 * thick[0]['carburised_depth']:.0f} µm, "
            f"{100 * thick[0]['layer_share']:.1f} % of the section, lowered the minimum "
            f"creep rate by {_span([r['measured_reduction'] for r in thick])} in "
            f"{count(len(thick))} tests. A uniform layer needs a creep strength of "
            f"{_span(needed, 3)} times the bulk's to do that; its peak hardness is "
            f"{sig(thick[0]['hardness_ratio'], 2)} times the bulk's and its proof stress "
            f"{sig(study['proof_stress_ratio'], 2)} times. With creep strength proportional "
            f"to local hardness and nothing fitted, the reduction comes out at {_span(graded)}. "
            f"The creep-rate ratio of {earlier['creep_rate_ratio']:.0f} from my thesis "
            f"[@cakstins2020] is a strength ratio of {sig(earlier['strength_ratio'], 3)} "
            f"and predicts a reduction of {sig(thick[0]['reduction_with_earlier_ratio'], 2)}. "
            f"One test with a {1000 * thin['carburised_depth']:.0f} µm layer does not fit: it "
            f"needs a layer {sig(thin['strength_ratio_needed'], 2)} times stronger "
            "(@fig:note).",
            "**A uniform layer with average properties is exact for the creep rate and wrong "
            "at the surface.** Proved for Norton creep with one exponent: a uniform layer "
            "with the area mean of the creep strength has the steady creep rate and load "
            "share of the graded layer. For the published layers graded "
            f"as their hardness, the stress at the surface is {_span(surface_stress, 3)} times "
            "the uniform layer's, and with a published stress-modified ductility "
            f"[@spindler2006] the damage rate there is {_span(surface_damage)} times higher.",
            "**The depth of cracking follows the creep strain and hardly the creep rate.** "
            f"Among the {damage['tests']} sectioned tests, those stopped at the same creep "
            "strain, whose creep rates differed by factors of "
            f"{_span([pair['rate_ratio'] for pair in pairs])}, had mean crack depths within "
            f"a factor of {_span([pair['depth_ratio'] for pair in pairs])} of each other. In "
            "the model every slice has the creep strain the specimen records, to within the "
            "distance of finding 5, so the crack depth marks where the ductility equals that "
            "strain: an effective ductility that rises from near zero at the surface to "
            f"{_span([row['strain_at_carburised_depth'] for row in full], 3)} % at the "
            "carburised depth. No single ductility of the layer describes it.",
            "**Under pressure, a layer does not change the multiaxial ductility of the "
            "surface.** Proved for a long closed tube whose creep strength varies with radius "
            "in any way: at an outer surface with no pressure on it the triaxiality is "
            "$1\\/sqrt(3)$ with or without a layer, so Spindler's factor [@spindler2004] "
            "there is unchanged. The layer changes its own damage only through its stress, "
            "its creep rate and its uniaxial ductility. If the "
            "factor holds in the layer, the cracking that reached the carburised depth at "
            "about 1.4 % creep strain in the uniaxial tests would reach it in a tube at a "
            f"hoop creep strain of {_span(in_a_tube)} %. I had no tube test to check that "
            "prediction against.",
            "**Effects that turned out small.** Before the steady state, the creep strain "
            "of each slice stays within a fixed distance of the steady-state line at every "
            "instant (proved): in these specimens "
            f"−{sig(-min(over), 1)} to +{sig(max(over), 1)} % strain, of either sign. "
            "A layer that hardens under a held load, as in plant, ends with less creep strain "
            f"than the section, by {_span(lag)} % at 240 MPa. The radial and hoop stresses "
            "in a round test bar are known to matter little, and the model agrees: the "
            f"damage counted at the surface is {_span(counted)} of the uniaxial count.",
        ),
        text(
            "**How it was done.** In four steps: statements proved in the Lean proof",
            f"assistant ({_statements_proved()} across the three parts), closed forms by",
            "computer algebra, solvers written for this work where no closed form exists, and",
            "comparison with the published tests. Findings 1 and 3 are tests read through the",
            "proved formulas, not theorems.",
        ),
        text(
            "**I have high confidence that the mathematics is correct: Lean accepts no step",
            "of a proof on trust. I do not have that confidence in the assumptions the",
            "mathematics starts from. Those need the engineering judgement of someone who",
            "knows the subject.** The assumptions: the slices strain together; all follow",
            "Norton creep with one exponent; the creep strength of a graded layer follows its",
            "hardness; the minimum creep rate of a test is the steady state; Spindler's",
            "factor, fitted to bulk material, holds in the layer; oxide, residual stress from",
            "carburising and the effect of the cracks on the stress are left out. With only",
            "public papers to hand, I cannot judge how much of this is known or how useful it",
            "is.",
        ),
        tb.figure(
            figures.strength_needed(results, height=0.29),
            caption=(
                "Creep strength each test needs of a uniform layer. Second cast: one "
                "as-received test and a borrowed exponent."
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
            "layer, so by finding 2 both are mean strengths. Is the difference understood? "
            "It decides whether the layer sheds or gains load during a dwell.",
            "**Is the bound in finding 5 already known?** It looks like a special case of "
            "the classical deformation bounds for creep. If so, I would rather cite it than "
            "claim it.",
        ),
        bullets(
            f"**More, if it is of interest:** {papers}, with proofs and code: "
            f"[{url.removeprefix('https://')}]({url}).",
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
