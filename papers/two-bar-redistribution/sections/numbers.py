"""Section 4: numbers for carburised Type 316H steel."""

from __future__ import annotations

import tabard as tb

import figures
import tables
from context import Context
from wording import count, hours, percent_less, sig, text


def _percent(strain: float, digits: int = 2) -> str:
    return sig(100.0 * strain, digits)


def section(paper: Context) -> list:
    results = paper.results
    n = paper.numbered
    specimen = results["specimen"]
    matching = results["matching"]["rows"]
    (central,) = (
        row
        for row in matching
        if row["layer_modulus"] == 205e3 and row["creep_rate_reduction"] == 22.0
    )
    fractions = [row["start_over_steady_layer"] for row in matching]
    cases = results["cases"]["rows"]
    elastic = [row for row in cases if row["loading"] == "elastic"]
    plastic = [row for row in cases if row["loading"] == "plastic"]
    constants = [row["time_constant"] for row in elastic]
    elastic_life = [
        row["life"][1]["two_bar"] / row["life"][1]["steady_estimate"] for row in elastic
    ]
    high = [row for row in plastic if row["load"] == 260.0]
    middle = [row for row in plastic if row["load"] == 200.0 and row["layer_share"] < 0.5]
    low = [row for row in plastic if row["load"] == 140.0]

    def layer_life(row: dict) -> float:
        return row["life"][1]["two_bar"] / row["life"][1]["steady_estimate"]

    # The proved bound on the layer's life: the steady-state line reaches the ductility less
    # the allowance no later than the layer reaches the ductility.
    ductility = 0.0075
    shedding = [row for row in plastic if row["shedding_bar"] == 1]
    bound_gap = max(layer_life(row) - (1.0 - row["allowance"] / ductility) for row in shedding)
    assert min(layer_life(row) - (1.0 - row["allowance"] / ductility) for row in shedding) >= 0
    history = results["history"]
    undershoot = 1.0 - min(row["lowest_strain_rate_over_steady"] for row in cases)
    control = results["displacement_control"]["rows"]
    sens = results["sensitivity"]
    base, *_ = (r for r in sens["rows"] if r["layer_proof_stress"] == 400.0)
    stronger, *_ = (r for r in sens["rows"] if r["layer_proof_stress"] != 400.0)
    gone = min(
        (r for r in sens["rows"] if r["layer_proof_stress"] == 400.0),
        key=lambda r: abs(r["layer_over_strain"]),
    )
    assert abs(gone["layer_life_over_steady"] - 1.0) < 0.005, "the text says the effect is gone"
    return [
        "## Numbers for carburised Type 316H steel {#sec:numbers}",
        text(
            "@tbl:data lists the properties. They are average values for a layer treated as",
            "one uniform material and serve to show sizes of effects; they are not assessment",
            "data. Both bars creep by Norton's law with the same exponent. The model",
            "@eq:model is integrated directly for the two creep strains with the LSODA method",
            "[@petzold1983] of SciPy [@virtanen2020], without using the reduction of",
            f"{n.name('reduction')}, so the solver is a check on the theorems and not a",
            f"consequence of them. The inequalities of {n.name('one-way')},",
            f"{n.name('strain-bound')} and {n.name('upper-bound')} are asserted at every",
            "stored instant of every case.",
        ),
        tables.data(),
        text(
            "**The steady state.** The thesis fitted the layer's creep coefficient to one",
            "test on a hollow specimen with a layer share of",
            f"{100 * specimen['layer_share']:.0f} %",
            f"at {specimen['stress']:.0f} MPa, whose minimum creep rate was",
            f"{specimen['rate_reduction_measured']} times lower than that of uncarburised",
            f"material. The steady state of {n.name('norton')} returns a factor of",
            f"{sig(specimen['rate_reduction_model'])}. This confirms the arithmetic and nothing",
            "more, since the coefficient came from that test through the same formula.",
        ),
        text(
            f"**Elastic loading.** The modulus ratio is {sig(central['modulus_ratio'])} and",
            f"the matching ratio $rho$ is {sig(central['matching_ratio'])}: a layer that",
            f"creeps {central['creep_rate_reduction']:.0f} times more slowly is, for the purpose",
            "of redistribution, almost exactly as much stronger in creep as it is stiffer.",
            f"After elastic loading the layer starts at {sig(central['start_over_steady_layer'])}",
            "of its steady-state stress. Over the ranges of the two properties the fraction",
            f"runs from {sig(min(fractions), 2)} to {sig(max(fractions), 2)} (@tbl:matching),",
            "so the data do not settle whether the layer sheds or gains stress. Either way",
            f"little is at stake. For the {count(len(elastic))} combinations of mean stress and",
            "layer share of @tbl:plastic loaded elastically, the allowance $a^*$ is",
            f"{_percent(min(r['allowance'] for r in elastic), 1)}",
            f"to {_percent(max(r['allowance'] for r in elastic), 1)} % strain, and the time for",
            "the layer to reach its ductility differs from the steady-state estimate by less",
            f"than {100 * max(abs(r - 1.0) for r in elastic_life):.0f} %. The time constant of",
            f"the redistribution runs from {hours(float(sig(min(constants), 2)))} to",
            f"{hours(float(sig(max(constants), 2)))} hours. The redistribution is slow, but",
            f"{n.name('strain-bound')} makes its duration irrelevant to the creep strain.",
        ),
        tables.matching(results),
        text(
            "**Plastic loading.** The mean stresses of interest exceed the proof stress of",
            "the bulk. If both bars are strained together along their tensile curves up to",
            "the mean stress, the bulk yields and the layer, which is much stronger, takes",
            "the load the bulk cannot. The plastic strain difference is the mismatch $m$ of",
            "@eq:model, and the layer starts the dwell far above its steady-state stress",
            "(@tbl:plastic). At 260 MPa it starts at",
            f"{min(r['start_stresses'][1] for r in high):.0f}",
            f"to {max(r['start_stresses'][1] for r in high):.0f} MPa against a steady",
            f"{min(r['steady_stresses'][1] for r in high):.0f} to",
            f"{max(r['steady_stresses'][1] for r in high):.0f} MPa. The layer then sheds the",
            f"excess, and by {n.name('strain-bound')} creeps at most $a^*$ more than the",
            f"steady state says: up to {_percent(max(r['allowance'] for r in high))} % strain",
            f"at 260 MPa, {_percent(min(r['allowance'] for r in middle))} to",
            f"{_percent(max(r['allowance'] for r in middle))} % for the thin layers at 200 MPa",
            f"and below {_percent(max(r['allowance'] for r in low), 1)} % at 140 MPa. Against a",
            f"layer ductility of {100 * ductility:.2f} % that is not negligible. The layer",
            f"reaches its ductility at {sig(min(layer_life(r) for r in high), 2)} to",
            f"{sig(max(layer_life(r) for r in high), 2)} of the steady-state estimate at 260 MPa",
            f"and at {sig(min(layer_life(r) for r in middle), 2)} to",
            f"{sig(max(layer_life(r) for r in middle), 2)} for the thin layers at 200 MPa. The",
            "theorem gives $1 - a^* \\/ epsilon_f$ as a lower bound on that ratio without any",
            f"integration, and the solver's ratio is within {sig(bound_gap, 1)} of it in every",
            "case in which the layer sheds. The bulk is hardly affected.",
        ),
        tables.plastic(results),
        text(
            "Two cautions apply to the upper rows. At 260 MPa the thin-layer cases need a",
            "loading strain of more than 1 %, which is more than the creep ductility assumed",
            "for the layer, and whether the layer survives such loading uncracked is outside",
            "the model; the published tests of @sec:tests report cracking of the layer on",
            "loading at 318 MPa and above and none at 260 MPa and below [@eatonmckay2022].",
            "And the layer's tensile curve is extrapolated far beyond its proof stress.",
        ),
        text(
            "**How firm is the early failure of the layer?** It rests on two layer",
            "properties, and @tbl:sensitivity varies both for a",
            f"{100 * sens['layer_share']:.0f} % layer at {sens['load']:.0f} MPa. With the",
            "thesis values the layer starts the dwell at",
            f"{sig(base['start_stresses'][1] / base['start_stresses'][0], 2)} times the stress of",
            "the bulk, because that is its tensile strength relative to the bulk at the",
            f"loading strain, and it ends at {sig(base['creep_strength_ratio'])} times, its",
            "creep strength relative to the bulk. The transient is the difference. With the",
            f"published proof stress of {stronger['layer_proof_stress']:.0f} MPa for the layer",
            "[@eatonmckay2022] in place of 400 MPa, the layer reaches its ductility",
            f"{percent_less(stronger['layer_life_over_steady'])} % sooner than the steady state",
            f"predicts, in place of {percent_less(base['layer_life_over_steady'])} %. If instead",
            "the layer is stronger in creep, the effect shrinks, and it is gone when the creep",
            f"strength ratio reaches about {sig(gone['creep_strength_ratio'], 2)}: the layer then",
            "starts at its steady-state stress. Beyond that the layer gains stress during",
            "the dwell and reaches its ductility a little later than the steady state",
            "predicts. Creep strength ratios of that size correspond to the creep-rate ratios",
            "of hundreds to thousands that the tests of @sec:tests would need. So the early",
            "failure of the layer is a result for the thesis properties. The theorems, the",
            "steady state and the allowance as a bound do not depend on them.",
        ),
        tables.sensitivity(results),
        text(
            f"@fig:redistribution shows the case of a {100 * history['layer_share']:.0f} % layer",
            f"loaded plastically to {history['load']:.0f} MPa. The solution of",
            f"@eq:single lies above the two-bar stress, as {n.name('upper-bound')} requires,",
            f"and by no more than {sig(history['largest_gap_to_single_point'], 2)} MPa: with the",
            "steady-state stress of the structure as its target and the elastic follow-up",
            "factor, the single-point model is here almost exact. The creep strains of the",
            "two bars leave the steady-state line in opposite directions and stay inside the",
            f"allowance of {_percent(history['allowance'])} %.",
        ),
        tb.figure(
            figures.redistribution(results),
            caption=(
                f"A {100 * history['layer_share']:.0f} % layer loaded plastically to "
                f"{history['load']:.0f} MPa. Left: stress in the layer in the two-bar model, "
                "with the single-point bound of @eq:single above it and the steady state "
                "below (logarithmic time axis). Right: creep strain of each bar beyond the "
                "steady-state line, with the redistribution allowance (shaded)."
            ),
            label="fig:redistribution",
        ),
        text(
            "**What a creep test would record.** Differentiating the reduction shows that",
            "the rate of the common total strain is the stiffness-weighted mean of the two",
            f"creep rates. In all {len(cases)} cases its lowest value over the dwell is within",
            f"{sig(100 * undershoot, 1)} % of the steady-state rate. A minimum creep rate",
            "measured on such a specimen is therefore the steady-state rate of the model,",
            "even if the test ends before the redistribution does.",
        ),
        text(
            "**No load.** As a check on the closed forms of",
            f"{n.name('displacement')}, two equal bars with a mismatch strain of",
            f"{_percent(abs(results['displacement_control']['mismatch']))} % and no load were",
            f"held for {hours(results['displacement_control']['hours'])} hours with a",
            "rate-dependent ductility. The solver's damage for the layer agrees with the",
            "closed form to the solver's tolerance, and falls by a factor of",
            f"{sig(control[0]['layer_damage'] / control[-1]['layer_damage'], 2)} as the partner's",
            f"creep coefficient is raised from zero to {control[-1]['partner_creep_factor']:.0f}",
            "times that of the bulk.",
        ),
    ]
