"""Section 4: the published creep tests on pre-carburised specimens."""

from __future__ import annotations

import tabard as tb

import figures
import tables
from context import Context
from wording import count, sig, text


def section(paper: Context) -> list:
    n = paper.numbered
    study = paper.results["published_tests"]
    rows = study["rows"]
    thick = [row for row in rows if row["layer_share"] > 0.05]
    (thin,) = (row for row in rows if row["layer_share"] <= 0.05)
    low, high = study["as_received_scatter"]
    ratios = [row["strength_ratio_needed"] for row in thick]
    rate_ratios = [row["creep_rate_ratio_needed"] for row in thick]
    stresses = [row["layer_stress_needed"] for row in thick]
    at_proof = [row["reduction_with_layer_at_proof"] for row in thick]
    specimen = study["specimen_proof_stress"]
    earlier = study["earlier_value"]
    undershoot = 1.0 - min(
        row["lowest_strain_rate_over_steady"] for row in paper.results["cases"]["rows"]
    )
    assert min(row["measured_reduction"] for row in thick) > high, "the text says so"
    assert thick[0]["reduction_with_earlier_ratio"] < high, "the text says so"
    return [
        "## Published creep tests on pre-carburised specimens {#sec:tests}",
        text(
            "Eaton-Mckay and co-authors tested two casts of Type 316H steel at 550 °C after",
            "pre-conditioning in simulated reactor gas, on solid specimens of 7 mm diameter",
            "[@eatonmckay2022]. For their cast with the higher manganese content they",
            "tabulate minimum creep rates as received and after two treatments:",
            f"{count(len(thick))} tests after 3000 hours at 600 °C, which gave a carburised",
            f"depth of {1000 * thick[0]['carburised_depth']:.0f} µm",
            f"({100 * thick[0]['layer_share']:.1f} % of the section), and one test after 8000",
            f"hours at 550 °C, with a depth of {1000 * thin['carburised_depth']:.0f} µm",
            f"({100 * thin['layer_share']:.1f} %). The depth is where the hardness is 120 % of",
            "that of the bulk. Tests that the authors report as cracked on loading are left",
            "out. Nothing in the present model is fitted to the carburised tests. Norton's law",
            f"is fitted to the {study['as_received_tests']} as-received rates of the same cast,",
            f"which gives $n = {sig(study['fitted_exponent'])}$; the as-received rates scatter",
            f"about the fit by factors of {sig(low, 2)} to {sig(high, 2)}.",
        ),
        text(
            "The tests are read here through the steady state of two bars, a uniform layer",
            f"of the measured depth on the bulk ({n.name('norton')}). Write $rho$ for the",
            "*creep strength ratio*, the stress of the layer over that of the bulk at one",
            "creep rate. The steady creep rate is then lower than the as-received rate by",
            "$(phi_1 + phi_2 rho)^n$ at every stress, and a measured reduction gives the",
            "$rho$ that the layer must have. The minimum creep rate of a test is taken to be",
            "the model's steady-state rate; in the cases of @sec:numbers the lowest strain",
            f"rate of the model during a dwell is within {sig(100 * undershoot, 1)} % of it.",
        ),
        tables.published(results=paper.results),
        tb.figure(
            figures.published_tests(paper.results),
            caption=(
                "Reduction of the minimum creep rate by pre-carburisation: published tests "
                "[@eatonmckay2022] against a uniform layer with the earlier creep-rate ratio, "
                "against the reduction that the deeper layer would give if it were held at its "
                "proof stress, and against the graded layer of @sec:graded. The band is the "
                "scatter of the as-received tests about their fit."
            ),
            label="fig:published",
        ),
        text(
            "**The deeper layer.** The measured reductions are",
            f"{sig(min(r['measured_reduction'] for r in thick), 2)} to",
            f"{sig(max(r['measured_reduction'] for r in thick), 2)}, all above the scatter band",
            "of the as-received tests. They need a layer that is",
            f"{sig(min(ratios))} to {sig(max(ratios))} times stronger in creep than the bulk",
            "(@tbl:published), which is a creep-rate ratio of",
            f"{float(sig(min(rate_ratios), 2)):.0f} to {float(sig(max(rate_ratios), 2)):.0f} at",
            f"one stress, and a layer stress of {float(sig(min(stresses), 2)):.0f} to",
            f"{float(sig(max(stresses), 2)):.0f} MPa. Three other published numbers for the",
            "same layer are of that size. Its peak hardness is",
            f"{sig(thick[0]['hardness_ratio'])} times that of the bulk. Its 0.2 % proof stress,",
            f"{study['layer_proof_stress']:.0f} MPa from tests on hollowed specimens, is",
            f"{sig(study['proof_stress_ratio'])} times the",
            f"{study['proof_stress_as_received']:.0f} MPa of the cast as received. And the",
            "proof stress of the carburised creep specimens themselves,",
            f"{specimen['measured'][0]:.0f} to {specimen['measured'][1]:.0f} MPa with a mean of",
            f"{specimen['measured_mean']:.0f} MPa, is what a layer",
            f"{sig(specimen['tensile_ratio'], 2)} times stronger than the bulk in tension would",
            "give, if the bulk is unchanged by the treatment (@tbl:data). So for this",
            "condition a uniform layer about twice as strong in creep as the bulk describes",
            "the measured rates, and about twice is also what its hardness and its tensile",
            "strength suggest. A layer held at its proof stress would give a reduction that",
            f"falls with test stress, from {sig(max(at_proof), 2)} to {sig(min(at_proof), 2)};",
            "the measured reductions show no such fall.",
        ),
        text(
            "**An earlier value.** The one creep-rate ratio for the layer that this work",
            f"found in earlier sources is {earlier['creep_rate_ratio']:.0f}. The author's thesis",
            "quotes it from a report that is not public, where it came from a single hollow",
            f"specimen that was {100 * earlier['specimen_layer_share']:.0f} % layer and crept",
            f"{earlier['specimen_reduction']} times more slowly than uncarburised material",
            "[@cakstins2020]. With that test's exponent it is a creep strength ratio of",
            f"{sig(earlier['strength_ratio'])}. A layer of that strength on the solid specimens",
            f"would lower the creep rate by {sig(thick[0]['reduction_with_earlier_ratio'])},",
            "inside the scatter band of the as-received tests, and would not account for what",
            "was measured (@fig:published). The two sets of tests, read with the same model,",
            f"differ by {sig(min(ratios) / earlier['strength_ratio'], 2)} to",
            f"{sig(max(ratios) / earlier['strength_ratio'], 2)} times in creep strength and by",
            "one to two orders of magnitude in creep rate. Cast, treatment and layer share",
            "all differ between them, and each is a uniform reading of a graded layer",
            "(@sec:graded). Tests on one cast and one treatment with the layer share varied,",
            "by the specimen's diameter or by hollowing it, would show directly whether the",
            "reduction follows $(phi_1 + phi_2 rho)^n$ with one $rho$.",
        ),
        text(
            "**The shallow layer.** The single test gave a reduction of",
            f"{sig(thin['measured_reduction'], 2)} with a layer of only",
            f"{100 * thin['layer_share']:.1f} % of the section. To explain it the layer would",
            f"have to be {sig(thin['strength_ratio_needed'], 2)} times stronger in creep than the",
            f"bulk and carry about {float(sig(thin['layer_stress_needed'], 2)):.0f} MPa,",
            f"{sig(thin['layer_stress_needed'] / study['layer_proof_stress'], 2)} times the",
            "proof stress quoted for the layer; its peak hardness is",
            f"{sig(thin['hardness_ratio'])} times that of the bulk. With the layer at that proof",
            f"stress the reduction would be {sig(thin['reduction_with_layer_at_proof'], 3)}.",
            "Shedding load to a layer of the measured depth cannot explain this test with",
            "any credible layer strength. It is one test, and one test in a cast with the",
            "scatter shown proves little; but the size of the gap makes it worth repeating.",
        ),
        text(
            "**What can and cannot be concluded.** For the heavier treatment the published",
            "creep rates, hardness and proof stresses fit one picture: a layer about twice as",
            "strong as the bulk, in creep as in tension. For the lighter treatment they do",
            "not fit any uniform layer. The model leaves things out that bear on both. The",
            "oxide scale and the metal it consumed are ignored. The layer is graded, and its",
            "hardened zone may carry load beyond the depth at which hardness has fallen to",
            "120 %; @sec:graded takes this up. The authors suggest the harder layer and a",
            "possible compressive residual stress in it. In this model a residual stress is a",
            "mismatch strain: it changes the start of the dwell and not the steady state, so",
            "it cannot change the minimum creep rate. The authors also cite a study that",
            "found no effect of thermal ageing alone during the shorter treatment.",
        ),
    ]
