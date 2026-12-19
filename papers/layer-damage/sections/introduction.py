"""Section 1: the question and what is found."""

from __future__ import annotations

from context import Context
from facts import facts, span
from wording import bullets, steps, text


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
            "**What is new here.** Novelty is claimed only in the sense that these were not",
            "found in the literature searched; R5 itself, R6 and internal reports were not",
            "available, and the work rests on public papers only.",
        ),
        bullets(
            f"*From published tests.* In {f.tests} sectioned tests the depth of cracking "
            "follows the creep strain and is insensitive to the creep rate (@sec:cracking).",
            "*From published tests.* The cracking gives an effective ductility that rises "
            "through the layer, from near zero at the surface to "
            f"{span([row['strain_at_carburised_depth'] for row in f.full], 3)} % at the "
            "carburised depth. A single ductility for the layer, as in the earlier estimate, "
            "does not describe it (@sec:cracking, @sec:ductility).",
            "*Model with a published ductility law.* The uniform layer that is exact for the "
            "creep rate understates the damage rate at the surface by a factor of "
            f"{span(f.surface_factors)} (@sec:ductility).",
            "*Proved for a uniform layer hardened at once, solver otherwise.* A layer that "
            "hardens under load lags the section in creep strain, by at most an elastic "
            f"strain ({n.name('service')}, @sec:service). The difference between a "
            "pre-carburised specimen and plant is therefore bounded, and small.",
            "*Solver, with the steady state proved.* The radial and hoop stresses of a round "
            "bar, which bars in parallel leave out, change the damage counted at the surface "
            "by a few per cent, in the safe direction (@sec:sideways).",
        ),
        text(
            "**What is known and used here.** The slices of a section that strain together",
            "share one creep strain to within an elastic strain, which Part II made exact as",
            "the redistribution allowance. That a stronger layer carries more stress and",
            "that a ductility which falls with stress is then lower in it are immediate.",
            "That plastic or creep strain in the core puts a layer into hoop compression is",
            "well known, and in the analyses of [@cakstins2020] it had gone by the end of the",
            "dwell. These are stated in",
            "@sec:setting as six short propositions, machine-checked, with proofs in",
            "Appendix A. They are the scene, not the findings.",
        ),
        text(
            "Everything here is uniaxial loading. A pressurised cylinder adds a multiaxial",
            "stress state that does not die away and with it a ductility that depends on",
            "triaxiality; that is the subject of Part IV.",
        ),
    ]
