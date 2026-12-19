"""Section 1: the question, what is new here, and what is known and used."""

from __future__ import annotations

from context import Context
from wording import bullets, sig, text


def _span(values: list[float], digits: int = 3) -> str:
    return f"{sig(min(values), digits)} to {sig(max(values), digits)}"


def _whole(values: list[float]) -> str:
    low, high = (f"{float(sig(value, 2)):.0f}" for value in (min(values), max(values)))
    return f"{low} to {high}"


def section(paper: Context) -> list:
    n = paper.numbered
    results = paper.results
    study = results["published_tests"]
    thick = [row for row in study["rows"] if row["layer_share"] > 0.05]
    needed = [row["strength_ratio_needed"] for row in thick]
    rate_ratios = [row["creep_rate_ratio_needed"] for row in thick]
    earlier = study["earlier_value"]
    published = [
        row
        for row in results["cases"]["rows"]
        if row["strength_ratio"] > earlier["strength_ratio"] + 1e-9
    ]
    over = [100 * row["layer_over_strain"] for row in published]
    surface = [
        shape["surface_stress_over_uniform"]
        for row in results["uniform_or_graded"]["rows"]
        for shape in row["by_shape"].values()
    ]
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
        text(
            "**What is new here.** Each item names its kind of evidence. *New* means not found",
            "in the literature that was searched, and no more (@sec:limits).",
        ),
        bullets(
            f"*A bound on creep strain that needs no redistribution time.* The creep strain "
            f"of each bar is within one elastic follow-up strain, the *redistribution "
            f"allowance*, of the steady-state line at every instant, whether or not the "
            f"redistribution is complete ({n.name('strain-bound')}; proved in Lean).",
            f"*The same for any number of bars.* Every creep strain, the total strain and "
            f"every stress stay within the spread of the elastic over-strains at the start "
            f"({n.name('many-bars')}; proved in Lean). The slices of a graded layer are the "
            f"application.",
            f"*A link to the assessment equation.* The relaxation equation with primary load, "
            f"with the bar's own steady-state stress as the primary stress, bounds the stress "
            f"and the damage of the bar that sheds load from above; the steady state bounds "
            f"them from below ({n.name('upper-bound')}; proved in Lean).",
            f"*What a uniform layer with average properties keeps and loses.* A uniform layer "
            f"with the area mean of the creep strength gives the steady creep rate of a "
            f"graded layer exactly, and the two other natural averages lie either side of it "
            f"({n.name('uniform-equivalent')}, {n.name('other-averages')}; proved in Lean). It "
            f"does not give the stress within the layer: for the published layers, graded as "
            f"their hardness, the stress at the surface is {_span(surface)} times that of the "
            f"uniform layer (formula evaluated on published hardness values, with an assumed "
            f"profile between them; @sec:graded).",
            f"*How strong the layer is in creep.* Published creep rates of pre-carburised "
            f"specimens, read through the steady state, need a layer {_span(needed, 2)} times "
            f"stronger in creep than the bulk: a creep-rate ratio of {_whole(rate_ratios)} at "
            f"one stress, against an earlier value of {earlier['creep_rate_ratio']:.0f}. "
            f"That is what the layer's published hardness and proof stress suggest. One test "
            f"on a thin layer falls outside the model (read from published tests; "
            f"@sec:tests). A layer graded as its measured hardness, with nothing fitted, "
            f"explains one set of tests and not the others (@sec:graded).",
            f"*The transient in those specimens is bounded, and its sign is open.* After "
            f"plastic loading the layer sheds stress if it is stronger in tension than in "
            f"creep, relative to the bulk, and gains stress otherwise. The published values "
            f"allow either, and bound the layer's creep strain to within {sig(min(over), 1)} "
            f"to +{sig(max(over), 1)} % strain of the steady-state line (closed form, checked "
            f"against a solver that does not use the theorems; @sec:numbers).",
        ),
        text(
            "**What is known and used here.** @sec:model states these without proof, and",
            "Appendix A proves them. The one tool of the proofs is the comparison principle",
            f"of the earlier paper ({n.name('comparison')}).",
        ),
        bullets(
            f"The stress of either bar obeys the single-point relaxation equation with the "
            f"follow-up factor of a bar beside an elastic partner, which is classical "
            f"[@robinson1955; @boylenakamura1987] ({n.name('reduction')}). Every theorem of the "
            f"earlier paper about a dwell then applies.",
            f"Each stress moves one way to its steady-state value and does not overshoot "
            f"({n.name('one-way')}).",
            f"A partner that creeps faster leaves more stress on the other bar "
            f"({n.name('partner')}).",
            f"For Norton creep the steady state is classical [@hyde1996; @cakstins2020]. "
            f"Elastic loading already gives it when $E_2\\/E_1 = (A_1\\/A_2)^(1\\/n)$, which "
            f"follows in two lines ({n.name('norton')}); so does the steady state of many "
            f"bars ({n.name('graded-steady')}).",
            f"With no load, a mismatch stress relaxes as a single point with a larger creep "
            f"coefficient ({n.name('displacement')}).",
        ),
        text(
            "**The limits of the claim.** Structures of two or more bars under cyclic load",
            "have been solved for shakedown and ratchetting, for clad components",
            "[@messner2018] and for twin-wall blades with creep [@skamniotis2022]; those",
            "analyses address the cyclic state and not the transient of a single dwell with",
            "two creep laws. Approximate allowances for redistribution, of the form of a",
            "steady creep strain plus an elastic strain, are reported for the assessment of",
            "creep crack growth in sources that were not available to this work. The bounds",
            "above are exact, two-sided and machine-checked for this structure. No claim is",
            "made that they are absent from textbooks on creep of structures, which could not",
            "be consulted.",
        ),
    ]
