"""Section 5: the published creep tests on pre-carburised specimens."""

from __future__ import annotations

import tabard as tb

import figures
import tables
from context import Context
from two_material_creep import precarburised_tests
from wording import count, sig, text


def section(paper: Context) -> list:
    study = paper.results["published_tests"]
    rows = study["rows"]
    thick = [row for row in rows if row["layer_share"] > 0.05]
    (thin,) = (row for row in rows if row["layer_share"] <= 0.05)
    low, high = study["as_received_scatter"]
    ratios = [row["creep_rate_ratio_needed"] for row in thick]
    stresses = [row["layer_stress_needed"] for row in thick]
    depths = [row["carburised_depth_needed"] for row in thick]
    at_proof = [row["reduction_with_layer_at_proof"] for row in thick]
    specimen = paper.results["specimen"]
    assert min(row["measured_reduction"] for row in thick) > high, "the text says so"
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
            f"is fitted to the {len(precarburised_tests.AS_RECEIVED)} as-received rates of the",
            "same cast, which gives",
            f"$n = {sig(study['fitted_exponent'])}$; the as-received rates scatter about the",
            f"fit by factors of {sig(low, 2)} to {sig(high, 2)}. The layer creeps",
            f"{study['creep_rate_reduction_used']:.0f} times more slowly, as in @sec:numbers.",
            "By the last paragraph of @sec:numbers the model's minimum creep rate is its",
            "steady-state rate, which for Norton creep is lower than the as-received rate by",
            "$(phi_1 + phi_2 rho)^n$ at every stress.",
        ),
        tables.published(results=paper.results),
        tb.figure(
            figures.published_tests(paper.results),
            caption=(
                "Reduction of the minimum creep rate by pre-carburisation: published tests "
                "[@eatonmckay2022] against the two-bar steady state with a uniform layer, "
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
            "of the as-received tests. The two-bar steady state gives",
            f"{sig(thick[0]['two_bar_reduction'], 2)}, which is inside that band (@tbl:published,",
            "@fig:published). Three changes to the model would each close the gap, and the",
            "table sizes them. The layer would have to carry",
            f"{float(sig(min(stresses), 2)):.0f} to {float(sig(max(stresses), 2)):.0f} MPa, which",
            f"at the higher test stresses is at or above the {study['layer_proof_stress']:.0f} MPa",
            "that the authors quote as its proof stress; in steady state that means a",
            f"creep-rate ratio of {float(sig(min(ratios), 2)):.0f} to",
            f"{float(sig(max(ratios), 2)):.0f} in place of",
            f"{study['creep_rate_reduction_used']:.0f}. Or the load-bearing depth would have to",
            f"be {sig(min(depths), 2)} to {sig(max(depths), 2)} mm,",
            f"{sig(min(depths) / thick[0]['carburised_depth'], 2)} to",
            f"{sig(max(depths) / thick[0]['carburised_depth'], 2)} times the",
            "measured depth. Or the bulk itself would have to creep more slowly after the",
            "treatment. A layer held at its proof stress would give a reduction that falls",
            f"with test stress, from {sig(max(at_proof), 2)} to {sig(min(at_proof), 2)}; the",
            "measured reductions show no such fall.",
        ),
        text(
            "**The shallow layer.** The single test gave a reduction of",
            f"{sig(thin['measured_reduction'], 2)} with a layer of only",
            f"{100 * thin['layer_share']:.1f} % of the section, where the two-bar steady state",
            f"gives {sig(thin['two_bar_reduction'], 3)}. To explain it the layer would have to",
            f"carry about {float(sig(thin['layer_stress_needed'], 2)):.0f} MPa,",
            f"{sig(thin['layer_stress_needed'] / study['layer_proof_stress'], 2)}",
            "times its proof stress, and with the layer at its proof stress the reduction",
            f"would be {sig(thin['reduction_with_layer_at_proof'], 3)}. Shedding load to a layer",
            "of the measured depth cannot explain this test with any credible layer strength.",
            "It is one test, and one test in a cast with the scatter shown proves little; but",
            "the size of the gap makes it worth repeating.",
        ),
        text(
            "**What can and cannot be concluded.** The comparison shows that, in these tests,",
            "the average layer properties of @tbl:data and the measured depth do not account",
            "for the measured benefit to the creep rate. It does not show which of the three",
            "changes is the right one, and the model leaves things out that bear on it. The",
            "oxide scale and the metal it consumed are ignored. The layer is graded, and its",
            "hardened zone may carry load beyond the depth at which hardness has fallen to",
            "120 %; @sec:graded takes this up. The authors suggest the harder layer and a",
            "possible compressive residual",
            "stress in it. In this model a residual stress is a mismatch strain: it changes",
            "the start of the dwell and not the steady state, so it cannot change the minimum",
            "creep rate. The authors also cite a study that found no effect of",
            "thermal ageing alone during the shorter treatment.",
        ),
        text(
            "There is also a tension between the two sets of data used in this paper. The",
            f"creep-rate ratio of {study['creep_rate_reduction_used']:.0f} comes from a hollow",
            f"specimen that was {100 * specimen['layer_share']:.0f} % layer. The solid specimens",
            "of this section, a different cast and treatment, would need a ratio",
            f"{sig(min(ratios) / study['creep_rate_reduction_used'], 2)} to",
            f"{sig(max(ratios) / study['creep_rate_reduction_used'], 2)} times larger. One uniform",
            "layer with one creep-rate ratio does not",
            "describe both. Tests on one cast and one treatment with the layer share varied,",
            "by the specimen's diameter or by hollowing it, would show directly whether the",
            "reduction follows $(phi_1 + phi_2 rho)^n$, or its graded form @eq:graded.",
        ),
    ]
