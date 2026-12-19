"""Section 5: the time before the steady state in the published specimens."""

from __future__ import annotations

import tabard as tb

import figures
import tables
from context import Context
from wording import hours, sig, text


def _percent(strain: float, digits: int = 2) -> str:
    return sig(100.0 * strain, digits)


def section(paper: Context) -> list:
    results = paper.results
    n = paper.numbered
    study = results["published_tests"]
    specimen = study["specimen_proof_stress"]
    earlier = study["earlier_value"]["strength_ratio"]
    elastic = [r for r in results["elastic"]["rows"] if r["strength_ratio"] > earlier + 1e-9]
    (nearly,) = (
        r
        for r in results["elastic"]["rows"]
        if r["strength_ratio"] <= earlier + 1e-9 and r["modulus_ratio"] > 1.0
    )
    cases = results["cases"]["rows"]
    published = [row for row in cases if row["strength_ratio"] > earlier + 1e-9]
    shown = [row for row in published if row["load"] == 240.0 and row["layer_share"] > 0.05]
    cracking = results["cases"]["cracking_strain"]
    low_tensile, high_tensile = results["cases"]["tensile_ratios"]

    def time_ratio(row: dict) -> float:
        return row["time_to_cracking_strain_over_steady"]

    bound_gap = max(abs(time_ratio(row) - row["bound_on_that_ratio"]) for row in cases)
    thin_error = max(
        abs(row["thin_layer_estimate"] - row["layer_over_strain"])
        for row in cases
        if row["layer_share"] < 0.05
    )
    constants = [row["time_constant"] for row in published]
    history = results["history"]
    undershoot = 1.0 - min(row["lowest_strain_rate_over_steady"] for row in cases)
    control = results["displacement_control"]["rows"]
    assert (
        min(r["layer_over_strain"] for r in published)
        < 0
        < max(r["layer_over_strain"] for r in published)
    ), "the text says the transient can go either way"
    return [
        "## The time before the steady state in these specimens {#sec:numbers}",
        text(
            "@tbl:data lists the published values that are used. The bulk creeps by the",
            "Norton law fitted in @sec:tests and the layer by the same law at a stress lower",
            "by the creep strength ratio $rho$. Two values of $rho$ span what the tests on",
            f"the deeper layer need, {sig(min(r['strength_ratio'] for r in published))} and",
            f"{sig(max(r['strength_ratio'] for r in published))}, and the earlier value of",
            f"{sig(earlier)} is carried alongside. The model @eq:model is integrated directly",
            "for the two creep strains with the LSODA method [@petzold1983] of SciPy",
            f"[@virtanen2020], without using the reduction of {n.name('reduction')}, so the",
            "solver is a check on the theorems and not a consequence of them. The",
            f"inequalities of {n.name('one-way')}, {n.name('strain-bound')} and",
            f"{n.name('upper-bound')} are asserted at every stored instant of all",
            f"{len(cases)} cases: three stresses across the range of the tests, the two",
            "layer shares, two starts of the dwell and three values of $rho$.",
        ),
        tables.data(results),
        text(
            f"**Elastic loading.** By {n.name('norton')} elastic loading leaves nothing to",
            "redistribute when the ratio of the moduli equals $rho$. The modulus of the layer",
            "is not among the published values read for this work; increases of 25 to 30 %",
            "over the bulk are quoted in the thesis [@cakstins2020], and ratios of 1.0 and",
            "1.3 are tried. With the $rho$ that the tests need, the layer is much stronger in",
            "creep than it is stiff. After elastic loading it starts at",
            f"{sig(min(r['start_over_steady_layer'] for r in elastic), 2)} to",
            f"{sig(max(r['start_over_steady_layer'] for r in elastic), 2)} of its steady-state",
            "stress and gains stress during the dwell (@tbl:matching); its creep strain then",
            "lags the steady-state line, by no more than",
            f"{_percent(max(-r['layer_over_strain'] for r in elastic))} % strain",
            f"({n.name('strain-bound')}). With the earlier value and the higher modulus ratio",
            "the two ratios nearly match and the layer starts at",
            f"{sig(nearly['start_over_steady_layer'], 2)} of its steady-state stress.",
        ),
        tables.elastic(results),
        text(
            "**Plastic loading.** All the test stresses exceed the proof stress of the bulk,",
            "so the stresses at the start of the dwell are set by plasticity. The tensile",
            "curve of the layer is not published. What matters to the model is one number,",
            "the *tensile ratio* $tau$: the stress of the layer over that of the bulk when",
            "loading ends. The start and the steady state then have the same form,",
        ),
        tb.equation(
            "sigma_1 (0) = P / (phi_1 + phi_2 tau), quad sigma_1^* = P / (phi_1 + phi_2 rho), "
            "quad a^* approx P / E_2 (tau - rho)",
            label="eq:thin",
        ),
        text(
            "with the layer at $tau$ and $rho$ times these. The last expression is the",
            f"redistribution allowance of {n.name('strain-bound')} in the limit of a thin",
            "layer, with its sign. *The layer sheds stress if it is stronger in tension than",
            "in creep, relative to the bulk, and gains stress if it is stronger in creep; the",
            "allowance is the elastic strain of the mean stress times the difference of the",
            "two ratios.* For the published specimens $tau$ lies between about",
            f"{sig(low_tensile, 2)} and {sig(high_tensile)}: the proof stress of the layer over",
            f"that of the bulk is {sig(study['proof_stress_ratio'])}, which is $tau$ if the two",
            "tensile curves have the same shape and both bars have yielded, and the proof",
            f"stress of the carburised specimens implies {sig(specimen['tensile_ratio'], 2)}",
            "(@tbl:data). With $rho$ between",
            f"{sig(min(r['strength_ratio'] for r in published))} and",
            f"{sig(max(r['strength_ratio'] for r in published))} the difference can have either",
            "sign.",
        ),
        tables.plastic(results),
        text(
            "@tbl:plastic gives the deeper layer at 240 MPa. With the values of $rho$ that",
            "the tests need, the over-strain of the layer runs from",
            f"{_percent(min(r['layer_over_strain'] for r in shown), 1)} to",
            f"{_percent(max(r['layer_over_strain'] for r in shown))} % strain there, and from",
            f"{_percent(min(r['layer_over_strain'] for r in published), 1)} to",
            f"{_percent(max(r['layer_over_strain'] for r in published))} % over all stresses and",
            "both layers. In most of the conditions tested, the published tests report cracks",
            "as deep as the carburised layer",
            f"once the creep strain of the specimen has reached {100 * cracking:.1f} %",
            "[@eatonmckay2022], which gives a scale: the layer's creep strain reaches",
            f"{100 * cracking:.1f} % at {sig(min(time_ratio(r) for r in published), 2)} to",
            f"{sig(max(time_ratio(r) for r in published), 2)} of the time the steady state",
            f"gives. {n.name('strain-bound')} gives $1 - a^* \\/ epsilon$ as a bound on that",
            "ratio for a strain $epsilon$, without any integration, and the solver's ratio is",
            f"within {sig(bound_gap, 1)} of it in every case. For the thin layer @eq:thin is",
            f"within {_percent(thin_error, 1)} % strain of the exact allowance. The time",
            f"constant of the redistribution is {hours(float(sig(min(constants), 2)))} to",
            f"{hours(float(sig(max(constants), 2)))} hours, and by {n.name('strain-bound')} it",
            "does not matter to the creep strain.",
        ),
        text(
            "The transient in these specimens is therefore bounded but not determined. The",
            "published values say that the layer is about twice as strong as the bulk both",
            "in tension and in creep, and the transient is the difference of the two. Its",
            "sign and size await a tensile curve and a creep rate measured on the same layer",
            "material at the same temperature.",
        ),
        text(
            f"@fig:redistribution shows the deeper layer loaded to {history['load']:.0f} MPa",
            f"with $tau = {sig(history['tensile_ratio'])}$ and",
            f"$rho = {sig(history['strength_ratio'])}$, the largest transient that the published",
            "values allow at that stress. The solution of @eq:single lies above the two-bar",
            f"stress, as {n.name('upper-bound')} requires, and by no more than",
            f"{sig(history['largest_gap_to_single_point'], 2)} MPa: with the steady-state stress",
            "of the structure as its target and the elastic follow-up factor, the",
            "single-point model is here almost exact. The creep strains of the two bars",
            "leave the steady-state line in opposite directions and stay inside the",
            f"allowance of {_percent(history['allowance'])} %.",
        ),
        tb.figure(
            figures.redistribution(results),
            caption=(
                f"The {100 * history['layer_share']:.1f} % layer loaded plastically to "
                f"{history['load']:.0f} MPa. Left: stress in each bar over the applied stress, "
                "which is the stress in a bar without a layer, with the single-point bound of "
                "@eq:single on the layer and the steady states (logarithmic time axis). "
                "Right: creep strain of each bar beyond the "
                "steady-state line, with the redistribution allowance (shaded)."
            ),
            label="fig:redistribution",
        ),
        text(
            "**What a creep test would record.** Differentiating the reduction shows that",
            "the rate of the common total strain is the stiffness-weighted mean of the two",
            f"creep rates. In all {len(cases)} cases its lowest value over the dwell is within",
            f"{sig(100 * undershoot, 1)} % of the steady-state rate. A minimum creep rate",
            "measured on such a specimen is therefore close to the steady-state rate of the",
            "model, even if the test ends before the redistribution does.",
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
