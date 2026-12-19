"""Section 6: a layer graded in depth, against the published tests."""

from __future__ import annotations

import math

import tables
from context import Context
from wording import count, sig, text


def _percent(strain: float, digits: int = 2) -> str:
    return sig(100.0 * strain, digits)


def _span(values: list[float], digits: int = 3) -> str:
    low, high = sig(min(values), digits), sig(max(values), digits)
    return low if low == high else f"{low} to {high}"


def _whole(values: list[float]) -> str:
    low, high = (f"{float(sig(value, 2)):.0f}" for value in (min(values), max(values)))
    return low if low == high else f"{low} to {high}"


def section(paper: Context) -> list:
    n = paper.numbered
    study = paper.results["graded_layer"]
    deep, shallow, low_mn = study["rows"]
    loading = paper.results["graded_loading"]
    proof_deep, proof_shallow = loading["proof_stress"]
    same, stronger = loading["rows"]

    def reductions(row: dict) -> list[float]:
        return [shape["reduction"] for shape in row["by_shape"].values()]

    def powers(row: dict) -> list[float]:
        return [p for shape in row["by_shape"].values() for p in shape["power_needed"]]

    excess = [shape["mean_hardness_excess"] for shape in deep["by_shape"].values()]
    heavy, light, _ = (
        list(row["by_shape"].values()) for row in paper.results["uniform_or_graded"]["rows"]
    )

    def strengths(shapes: list[dict], average: str) -> list[float]:
        return [shape["strength"][average] for shape in shapes]

    def ratios(shapes: list[dict], average: str) -> list[float]:
        return [shape["creep_rate_ratio"][average] for shape in shapes]

    def lowered(shapes: list[dict], average: str) -> list[float]:
        return [shape["reduction"][average] for shape in shapes]

    spread = [
        shape["creep_rate_ratio"]["mean_reduction"] / shape["creep_rate_ratio"]["mean_coefficient"]
        for shape in heavy
    ]
    for shape in heavy + light:
        assert math.isclose(shape["reduction"]["mean_strength"], shape["reduction_graded"])
    assert same["spread"] < 1e-9, "the text says the transient is absent"
    assert min(deep["measured_reduction"]) < max(reductions(deep)), "the text says they overlap"
    return [
        "## A layer graded in depth {#sec:graded}",
        text(
            "The uniform layer of @sec:tests uses one number for a layer that the tests'",
            "authors measured in more detail. For each treatment they give the hardness of",
            "the bulk, the peak hardness",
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
            f"{sig(max(deep['measured_reduction']))} measured (@tbl:graded,",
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
            "received and the exponent of the other cast had to be borrowed.",
        ),
        text(
            "**What can and cannot be concluded.** No single relation between hardness and",
            "creep strength fits these data: the power needed is near one, above two and",
            "about four in the three published conditions. Under the stated profile",
            "assumptions the benefit of carburisation to the minimum creep rate is therefore",
            "not a function of the",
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
        "### A uniform layer with average properties {#sec:average}",
        text(
            f"{n.name('uniform-equivalent')} and {n.name('other-averages')} say what a uniform",
            "layer with average properties keeps and what it loses. @tbl:averages puts numbers",
            "on them for the published conditions, under the hypothesis of this section and",
            "for a uniform layer of the published depth. For the heavier treatment of the High",
            f"Mn cast the equivalent layer has {_span(strengths(heavy, 'mean_strength'))} times",
            "the strength of the bulk, a creep-rate ratio of",
            f"{_whole(ratios(heavy, 'mean_strength'))}. The mean of the creep coefficient over",
            f"the same layer gives a ratio of {_whole(ratios(heavy, 'mean_coefficient'))}, and a",
            "uniform layer with it lowers the creep rate of the specimen by",
            f"{_span(lowered(heavy, 'mean_coefficient'))} where the graded layer gives",
            f"{_span(lowered(heavy, 'mean_strength'))}. The mean of the rate reduction gives a",
            f"ratio of {_whole(ratios(heavy, 'mean_reduction'))} and a reduction of",
            f"{_span(lowered(heavy, 'mean_reduction'))}. One layer therefore has three",
            '"average" creep-rate ratios that differ by a factor of',
            f"{_whole(spread)} between the lowest and the highest, and only one of them",
            "reproduces the creep rate of the specimen.",
        ),
        tables.averages(paper.results),
        text(
            "**What the uniform layer loses is the stress within the layer.** At the surface",
            "the steady-state stress is",
            f"{_span([s['surface_stress_over_uniform'] for s in heavy])} times that of the",
            "equivalent uniform layer for the heavier treatment and",
            f"{_span([s['surface_stress_over_uniform'] for s in light])} times for the lighter",
            "one. A damage calculation that depends on stress, through a ductility that falls",
            "with stress or through cracking of the surface on loading, needs the local value.",
            "**What it keeps is the creep strain.** The slices share one total strain, and by",
            f"{n.name('many-bars')} the creep strains of any two of them differ by at most",
            "twice the spread of the elastic over-strains at the start, however the layer is",
            "graded. Where a calculation of strain-based damage with a uniform layer differs",
            "from one with the graded layer, it is therefore through the local ductility and",
            "the local stress and, within that bound, not through the strain.",
        ),
        text(
            "Three limits apply. The results are for the steady state and for one creep",
            "exponent in every slice; with exponents that differ, no single uniform layer is",
            "equivalent at every load. The hardness profile is assumed. And as far as its",
            "public description goes, the earlier creep-rate ratio of @sec:tests was itself",
            "backed out of a specimen's creep rate with a uniform layer, which by",
            f"{n.name('uniform-equivalent')} makes it a mean strength: the difference between it",
            "and the published tests is not an effect of averaging. What the proposition does",
            "say is that a graded profile scaled to a stated mean creep coefficient is a",
            "stronger layer than the uniform one with that coefficient.",
        ),
        text(
            "**Loading and the transient under the same hypothesis.** If the tensile strength",
            "of each slice follows its hardness as well, and loading takes every slice into",
            "its plastic range, the 0.2 % proof stress of the section is the as-received",
            "value times the area mean of the hardness ratio:",
            f"{proof_deep['graded']:.0f} MPa for the heavier treatment and",
            f"{proof_shallow['graded']:.0f} MPa for the lighter one, against",
            f"{loading['proof_stress_as_received']:.0f} MPa as received. The proof stresses",
            "measured on the creep specimens are",
            f"{proof_deep['measured'][0]:.0f} to {proof_deep['measured'][1]:.0f} MPa (mean",
            f"{proof_deep['measured_mean']:.0f}) and {proof_shallow['measured'][0]:.0f} to",
            f"{proof_shallow['measured'][1]:.0f} MPa (mean {proof_shallow['measured_mean']:.0f}).",
            "The slices then start the dwell at exactly their steady-state stresses, because",
            "the start and the steady state divide the load by the same ratios: there is no",
            "transient at all. This is @eq:thin slice by slice, with every tensile ratio",
            "equal to its creep strength ratio.",
        ),
        text(
            "To see a transient, and to exercise the theorem for many bars, the tensile",
            f"ratio at the surface was raised to {sig(stronger['surface_tensile_ratio'])}, the",
            "ratio of the published proof stresses, with the creep strength still following",
            f"hardness. Loaded to {loading['load']:.0f} MPa, the surface slice then starts at",
            f"{stronger['surface_start_stress']:.0f} MPa against a steady",
            f"{stronger['surface_steady_stress']:.0f} MPa, and the spread of the over-strains,",
            f"which by {n.name('many-bars')} bounds every departure from the steady state, is",
            f"{_percent(stronger['spread'], 2)} % strain. The model @eq:bars was integrated for",
            f"{loading['slices']} rings and a core with the bounds of {n.name('many-bars')}",
            "asserted at every stored instant; the largest departure of a creep strain from",
            "the steady-state line was",
            f"{_percent(stronger['largest_departure_from_line'], 2)} %. The stress of",
            f"{count(stronger['slices_whose_stress_turns'])} slices in the middle of the layer",
            "did not move one way: it went beyond both its first and its last value, by up to",
            f"{sig(stronger['largest_stress_beyond_its_ends'], 1)} MPa. That is small, but it",
            "shows that one-way movement is a property of two bars.",
        ),
    ]
