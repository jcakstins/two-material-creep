"""Section 6: a layer graded in depth, against the published tests."""

from __future__ import annotations

import tables
from context import Context
from two_material_creep import carburised_316h as steel
from wording import count, sig, text


def _percent(strain: float, digits: int = 2) -> str:
    return sig(100.0 * strain, digits)


def section(paper: Context) -> list:
    n = paper.numbered
    study = paper.results["graded_layer"]
    deep, shallow, low_mn = study["rows"]
    loading = paper.results["graded_loading"]
    proof_deep, proof_shallow = loading["proof_stress"]
    specimen = study["thesis_specimen"]

    def reductions(row: dict) -> list[float]:
        return [shape["reduction"] for shape in row["by_shape"].values()]

    def powers(row: dict) -> list[float]:
        return [p for shape in row["by_shape"].values() for p in shape["power_needed"]]

    excess = [shape["mean_hardness_excess"] for shape in deep["by_shape"].values()]
    low_bulk, high_bulk = steel.LAYER_HARDNESS_HV
    uniform = [
        row["allowance"]
        for row in paper.results["cases"]["rows"]
        if row["loading"] == "plastic" and row["load"] == 200.0 and row["layer_share"] < 0.5
    ]
    surface_start, surface_steady = loading["start_stresses"][0], loading["steady_stresses"][0]
    assert surface_start < surface_steady, (
        "the text says the surface starts below its steady stress"
    )
    assert min(deep["measured_reduction"]) < max(reductions(deep)), "the text says they overlap"
    return [
        "## A layer graded in depth {#sec:graded}",
        text(
            "The uniform layer of @sec:tests is a simplification of the tests' authors' own",
            "data. For each treatment they give the hardness of the bulk, the peak hardness",
            "in the layer and the depth at which the hardness has fallen to 120 % of the bulk",
            "[@eatonmckay2022]. That invites a hypothesis with no free number: *the stress",
            "needed for a given creep rate is proportional to the local hardness.* By",
            f"{n.name('graded-steady')} the reduction of the minimum creep rate is then the",
            "$n$-th power of the area mean of the hardness ratio. The hardness profile between",
            "the two published values is in a source that was not read, so three shapes are",
            "tried: a straight line, an exponential, and the complementary error function of",
            "diffusion from the surface. The peak is taken to be at the metal surface, and",
            f"the section is cut into {study['slices']} rings and a core.",
        ),
        tables.graded(paper.results),
        text(
            "**The result is mixed, and the mix is the finding.** For the more heavily",
            "carburised condition of the High Mn cast the hypothesis gives a reduction of",
            f"{sig(min(reductions(deep)))} to {sig(max(reductions(deep)))}, depending on the",
            f"shape, against {sig(min(deep['measured_reduction']))} to",
            f"{sig(max(deep['measured_reduction']))} measured and",
            f"{sig(deep['uniform_layer_reduction'])} from the uniform layer (@tbl:graded,",
            "@fig:published). The mean hardness over the section is only",
            f"{_percent(min(excess), 2)} to {_percent(max(excess), 2)} % above the bulk; the",
            "exponent does the rest. The power of the hardness ratio that would match each",
            f"test exactly is {sig(min(powers(deep)), 2)} to {sig(max(powers(deep)), 2)}. So in",
            "this condition creep strength in proportion to hardness accounts for most or",
            "all of the measured benefit, with nothing fitted.",
        ),
        text(
            "It does not account for the other two. For the shallow layer the hypothesis",
            f"gives {sig(max(reductions(shallow)))} against",
            f"{sig(shallow['measured_reduction'][0])}",
            "measured in the one test, and the power of hardness needed is about",
            f"{sig(min(powers(shallow)), 1)}. For the Low Mn cast after the heavier treatment it",
            f"gives {sig(min(reductions(low_mn)), 2)} to {sig(max(reductions(low_mn)), 2)} against",
            f"about {sig(min(low_mn['measured_reduction']), 1)} in {count(low_mn['tests'])} tests;",
            "this last comparison is weak, because the cast has one published creep rate as",
            "received and the exponent of the other cast had to be borrowed. The hollow",
            "specimen of the thesis points the other way. Its measured reduction of",
            f"{steel.SPECIMEN_RATE_REDUCTION} needs, by @eq:graded, a mean creep strength",
            f"{_percent(specimen['mean_strength_excess_needed'], 2)} % above the bulk over the",
            f"section, or {_percent(specimen['excess_needed_within_layer'], 2)} % within the",
            "carburised part. Hardness reported for layers of that depth runs from",
            f"{low_bulk:.0f} HV in the bulk to {high_bulk:.0f} HV at the surface",
            "[@cakstins2020], a mean excess of about",
            f"{_percent(specimen['reported_hardness_excess_within_layer'], 1)} % if it falls in a",
            "straight line. That hardness was not measured on that specimen, so this is an",
            "indication only, but it suggests a creep strength that rose less than the",
            "hardness did.",
        ),
        text(
            "**What can and cannot be concluded.** No single relation between hardness and",
            "creep strength fits these data: the power needed is near one, above two and",
            "about four in the three published conditions, and the thesis specimen suggests",
            "less than one. Under the stated profile assumptions the benefit",
            "of carburisation to the minimum creep rate is therefore not a function of the",
            "hardness profile alone. The published data offer candidates and do not",
            "separate them. The bulk hardness is itself higher after the treatment at 600 °C",
            "than after the one at 550 °C in both casts, although the authors cite a study",
            "that found no effect of that ageing on creep. Most carburised conditions and",
            "stresses were tested once, and the as-received rates of the High Mn cast scatter",
            "by a factor of about 1.4 either way. The oxide and the metal beneath it are",
            "ignored here. What",
            "would separate them is a creep test on a carburised specimen and on a specimen",
            "given the same thermal history without the gas, both with a measured hardness",
            "profile.",
        ),
        text(
            "**Loading and the transient under the same hypothesis.** If the tensile strength",
            "follows hardness as well, the sliced section has a 0.2 % proof stress of",
            f"{proof_deep['graded']:.0f} MPa for the heavier treatment and",
            f"{proof_shallow['graded']:.0f} MPa for the lighter one, against",
            f"{loading['proof_stress_as_received']:.0f} MPa as received. The proof stresses",
            "measured on the creep specimens are",
            f"{proof_deep['measured'][0]:.0f} to {proof_deep['measured'][1]:.0f} MPa (mean",
            f"{proof_deep['measured_mean']:.0f}) and {proof_shallow['measured'][0]:.0f} to",
            f"{proof_shallow['measured'][1]:.0f} MPa (mean {proof_shallow['measured_mean']:.0f}).",
            "The tensile curve as received is the thesis's curve for the bulk moved to the",
            "published proof stress and modulus of this cast, so its hardening exponent is",
            f"borrowed. Loaded to {loading['load']:.0f} MPa, the surface slice starts the dwell",
            f"at {surface_start:.0f} MPa, a little *below* its steady-state stress of",
            f"{surface_steady:.0f} MPa. The spread of the over-strains, which by",
            f"{n.name('many-bars')} bounds every departure from the steady state, is",
            f"{_percent(loading['spread'], 2)} % strain, against allowances of",
            f"{_percent(min(uniform))} to {_percent(max(uniform))} % for the uniform thin layers",
            f"of @tbl:plastic. The model @eq:bars was integrated for {loading['slices']} rings",
            f"and a core with the bounds of {n.name('many-bars')} asserted at every stored",
            "instant; the largest departure of a creep strain from the steady-state line was",
            f"{_percent(loading['largest_departure_from_line'], 2)} %. The stress of",
            f"{count(loading['slices_whose_stress_turns'])} slices in the middle of the layer",
            "rose and then fell back, by up to",
            f"{sig(loading['largest_stress_beyond_its_ends'], 1)} MPa: small here, but enough to",
            "show that one-way movement is a property of two bars.",
        ),
        text(
            "This puts a condition on the early failure of the layer found in @sec:numbers.",
            "The layer is over-stressed after loading only if it is stronger in tension than",
            "in creep, relative to the bulk. With the average properties of @tbl:data it is,",
            "by a wide margin. If both strengths follow hardness it is not, and the transient",
            "all but disappears. Tests on layer material that give its tensile curve and its",
            "creep rate at the same temperature would settle which is nearer the truth; the",
            "data available to this work do not.",
        ),
    ]
