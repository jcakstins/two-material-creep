"""Section 1: the question and what is found."""

from __future__ import annotations

from context import Context
from facts import facts, span
from wording import steps, text


def section(paper: Context) -> list:
    n = paper.numbered
    results = paper.results
    f = facts(paper)
    earlier = results["earlier_values"]
    return [
        "## Introduction {#sec:introduction}",
        text(
            "Type 316H steel carburises in the carbon dioxide coolant of the advanced",
            "gas-cooled reactors. The carburised layer is harder than the bulk, creeps more",
            "slowly, and is less ductile, and creep and creep-fatigue cracks start in it. The",
            "R5 procedure [@ainsworth2006] counts creep damage by ductility exhaustion: creep",
            "strain over creep ductility. For a carburised component the quantity that matters",
            "is therefore the damage at the surface, which needs the creep strain there and",
            "the ductility there.",
        ),
        text(
            "An earlier estimate [@cakstins2020] took the steady state of a uniform layer on",
            "the bulk, with a creep ductility of the layer about",
            f"{earlier['ductility_reduction']:g} times below that of the bulk",
            f"({100 * earlier['layer_ductility']:g} % against",
            f"{100 * earlier['layer_ductility'] * earlier['ductility_reduction']:.1f} %), and",
            "noted that the analytical solutions left out the redistribution of stress before",
            "the steady state. Part II of this series [@cakstins2026b] treated that",
            "redistribution, and showed which uniform layer reproduces the creep rate of a",
            "graded one. This part turns to damage, and asks three questions.",
        ),
        steps(
            "What does the mechanics fix about the damage in each slice of the section, "
            "before any ductility is chosen?",
            "What do the published tests that were interrupted and sectioned say about the "
            "ductility through the layer?",
            "The test specimens were carburised first and loaded afterwards. In plant the "
            "layer forms while the component is under load. Does that change the damage?",
        ),
        text(
            "On the first, four results are machine-checked (@sec:results). The creep",
            "strain of each slice is the creep strain the specimen",
            "records, to within a fixed allowance, so what a calculation has to supply is the",
            "ductility of each slice and nothing else about its strain. On the second, the",
            f"depth of cracking in {f.tests} published tests follows the creep strain and is",
            "insensitive to the creep rate, and it gives an effective ductility that rises",
            "through the layer from near zero at the surface to",
            f"{span([row['strain_at_carburised_depth'] for row in f.full], 3)} % at the",
            f"carburised depth. On the third, {n.name('service')} gives the sign: a layer that",
            "hardens under load gains stress, so its creep strain is below that of the",
            "component, where a specimen carburised before loading can start with its layer",
            "over-stressed.",
        ),
        text(
            "Everything here is uniaxial. A pressurised cylinder adds a multiaxial stress",
            "state and with it a ductility that depends on triaxiality; that is the subject",
            "of the next part. R5 itself, R6 and internal reports were not available: the",
            "work rests on public papers only.",
        ),
    ]
