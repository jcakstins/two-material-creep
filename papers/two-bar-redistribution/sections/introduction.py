"""Section 1: why the two-bar model, what is known, what this paper adds."""

from __future__ import annotations

from context import Context
from wording import bullets, text


def section(paper: Context) -> list:
    n = paper.numbered
    return [
        "## Introduction {#sec:intro}",
        text(
            "Two situations in high-temperature plant put two materials side by side and make",
            "them strain together. In the carbon dioxide coolant of the advanced gas-cooled",
            "reactors,",
            "Type 316H steel grows a carburised surface layer that is stiffer and stronger than",
            "the metal beneath it, creeps more slowly and has a much lower creep ductility",
            "[@cakstins2020; @eatonmckay2022]. In a weldment, weld metal, heat-affected zone",
            "and parent metal differ in the same properties. The R5 procedure assesses both",
            "with stresses calculated for one homogeneous material: for a carburised component",
            "by lowering the ductility in the damage term, and for a weldment by factors on",
            "strain and endurance [@belrhiti2025]. The R5 and R6 newsletter of December 2024",
            "describes the carburisation advice as conservative, because it takes no benefit",
            "from the other properties of the layer, and reports that creep-fatigue tests on",
            "carburised specimens have been modelled analytically to explain the lower creep",
            "strain in the layer [@r5r6news56]. That modelling was not found in a public",
            "document.",
        ),
        text(
            "The simplest model of two materials that strain together is two bars in parallel.",
            "Its steady state under a constant load is classical: both bars creep at one rate,",
            "and the bar that creeps more slowly at a given stress carries the higher stress.",
            "It has been used for the carburised layer and extended to graded layers and",
            "concentric cylinders [@cakstins2020], where the two-bar solution is attributed to",
            "[@hyde1996]. The steady state says nothing about the time before it, and",
            "finite-element models of carburised specimens take $10^4$ to $10^5$ hours to",
            "redistribute, so that creep damage can start before the redistribution is",
            "complete.",
        ),
        text(
            "This paper treats that time before the steady state exactly, in the two-bar",
            "model, for any start of the dwell. It is the first of a planned series on",
            "structures of two materials: cyclic loading with plasticity, and thin- and",
            "thick-walled cylinders, are to follow. The method is the one of the earlier paper",
            "on a single material point [@cakstins2026], with one addition. A",
            "computer-algebra system derives the relations exactly, the Lean proof assistant",
            "checks the theorems built on them, a numerical solver that does not use the",
            "theorems puts numbers on them, and published tests are set against the result.",
        ),
        "**What is shown.**",
        bullets(
            f"*One equation.* The stress of either bar obeys the single-point relaxation "
            f"equation, with the follow-up factor of a bar beside an elastic partner and "
            f"with the difference of the two creep rates as the creep law ({n.name('reduction')}). "
            f"The follow-up factor for an elastic partner is classical "
            f"[@robinson1955; @boylenakamura1987]. Every theorem of the earlier paper about a "
            f"dwell then applies.",
            f"*One direction.* Each stress moves monotonically to its steady-state value and "
            f"does not overshoot ({n.name('one-way')}).",
            f"*A bound on creep strain that needs no redistribution time.* The creep strain of "
            f"each bar is within one elastic follow-up strain of the steady-state line at "
            f"every instant ({n.name('strain-bound')}).",
            f"*A link to the assessment equation.* The relaxation equation with primary load, "
            f"with the bar's own steady-state stress as the primary stress, bounds the stress "
            f"and the damage of the bar that sheds load from above; the steady state bounds "
            f"them from below ({n.name('upper-bound')}).",
            f"*A matching condition.* For Norton creep, elastic loading already gives the "
            f"steady-state stresses when $E_2\\/E_1 = (A_1\\/A_2)^(1\\/n)$ ({n.name('norton')}).",
            f"*Many bars.* For any number of bars the creep strains, the total strain and the "
            f"stresses stay within the spread of the elastic over-strains at the start "
            f"({n.name('many-bars')}); a graded layer is the application.",
            "*Published tests.* Published creep rates of pre-carburised specimens need a "
            "layer about twice as strong in creep as the bulk, which is what its published "
            "hardness and proof stress suggest, and far more than an earlier value "
            "(@sec:tests). A layer graded as its measured hardness, with nothing fitted, "
            "explains one set of tests and not the others (@sec:graded).",
            "*The transient.* After plastic loading the layer sheds stress if it is stronger "
            "in tension than in creep, relative to the bulk, and gains stress otherwise; the "
            "published values allow either (@sec:numbers).",
        ),
        text(
            "**What is claimed as new, and what is not.** The reduction, the follow-up factor",
            "and the steady state are known. Structures of two or more bars under cyclic load",
            "have been solved for shakedown and ratchetting, for clad components",
            "[@messner2018] and for twin-wall blades with creep [@skamniotis2022]; those",
            "analyses address the cyclic state and not the transient of a single dwell with",
            "two creep laws. Approximate allowances for redistribution, of the form of a",
            "steady creep strain plus an elastic strain, are reported for the assessment of",
            "creep crack growth in sources that were not available to this work. The",
            "statements above are exact, two-sided and machine-checked for this structure, and",
            "the matching",
            "condition, the bound by the single-point equation and the comparison with the",
            "published tests were not found in the literature that was searched (@sec:limits",
            "lists what was and was not read). No claim is made that they are absent from",
            "textbooks on creep of structures, which could not be consulted.",
        ),
    ]
