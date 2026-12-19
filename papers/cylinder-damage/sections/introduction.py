"""Section 1: the question, what is new here and what is known."""

from __future__ import annotations

from context import Context
from facts import RATE_FREE, facts, span
from wording import bullets, sig, steps, text


def section(paper: Context) -> list:
    n = paper.numbered
    f = facts(paper)
    layered = [s["surface_over_bore_damage"][RATE_FREE] for s in f.shapes]
    reduction = paper.results["steady_state"]["ductility_reduction"]
    return [
        "## Introduction {#sec:introduction}",
        text(
            "Parts II and III of this series treated a carburised section under uniaxial load",
            "as bars in parallel [@cakstins2026b; @cakstins2026c]. Part III found that the",
            "creep strain of every slice is the creep strain the specimen records, to within",
            "a fixed allowance, so that damage at the surface is set by the ductility there;",
            "and that in published tests the depth of cracking follows the creep strain. The",
            "components that carburise in the advanced gas-cooled reactors are tubes and",
            "headers under pressure. There the creep strain varies through the wall, and the",
            "stress state is multiaxial, which matters because creep ductility falls as the",
            "triaxiality of the stress rises [@spindler2004]. This part asks three questions.",
        ),
        steps(
            "Which results of Parts II and III carry over to a pressurised wall, and in what form?",
            "What does a harder layer do to the triaxiality, and so to the multiaxial "
            "ductility, at the surface and within itself?",
            "How far is the layer from the steady state while it is being reached, and does "
            "it matter whether the layer is there at loading or forms under pressure?",
        ),
        text(
            "**What is new here.** Each item names its evidence. None was found in the",
            "literature searched, which did not cover steady creep of graded cylinders.",
        ),
        bullets(
            "*A layer does not change the multiaxial ductility of the surface.* At a surface "
            "with no pressure on it the triaxiality is $1 \\/ sqrt(3)$ and Spindler's factor is "
            f"one number, {sig(f.surface_factor[RATE_FREE], 2)} for the constants of a "
            "ductility that does not depend on rate, with or without a layer; with the "
            f"pressure inside, nowhere in the wall is the factor lower ({n.name('stress-state')}, "
            "proved in Lean).",
            "*A layer does not raise the triaxiality within itself.* A uniform outer layer "
            "has exactly the triaxiality of the plain wall, and one that hardens towards the "
            f"surface has less ({n.name('layer-triaxiality')}, proved in Lean; the case of "
            "equality by computer algebra).",
            "*The averaged layer in a tube.* A uniform layer with the mean strength is exact "
            "for the creep rate and for the stress outside the layer, and understates the von "
            "Mises stress at the surface by a factor of "
            f"{span(f.over('surface_over_uniform'), 3)} for "
            f"the published layers, if creep strength follows hardness ({n.name('uniform')}, "
            "by hand from Lean statements of Parts II and III; the numbers from the closed "
            "form).",
            "*Where the damage is.* The strength of the layer helps it only through the creep "
            "rate of the whole wall, and the multiaxial factor cancels "
            f"({n.name('surface-damage')}, by computer algebra). With the earlier ductility "
            f"of the layer, {sig(reduction, 2)} times below the bulk's [@cakstins2020], the "
            "damage rate at the surface is "
            f"{span(layered)} times that at the bore.",
            "*Before the steady state.* The creep strain of the layer ends behind what the "
            f"diameter records by {span(f.lags())} % strain at a reference stress of "
            f"{f.reference_stress:.0f} MPa, whether the layer is there at loading or forms "
            "under load, and the triaxiality at the surface stays at or below its steady "
            "value (a solver written for this part; observations, not theorems).",
            "*A prediction, untested.* If Spindler's factor holds in the layer, the cracking "
            "that reached the carburised depth at "
            f"{span(f.uniaxial_strain, 3)} % creep strain in the uniaxial tests would reach "
            f"it in a tube at a hoop creep strain of {span(f.hoop_strain[RATE_FREE])} %, "
            "about half.",
        ),
        text("**What is known and used here.**"),
        bullets(
            "With no axial creep the axial force is that of closed ends "
            f"({n.name('closed-ends')}).",
            "In the steady state the creep strain rate at any depth is that of the outer "
            "surface times the square of the ratio of the radii, whatever the wall is made "
            f"of ({n.name('surface-strain')}).",
            f"The steady state of a wall of any grading ({n.name('steady')}). Steady creep "
            "of cylinders with graded properties has a literature of its own, which was not "
            "reviewed for this part: no claim is made that the formula is new. It is read "
            "here as bars in parallel in a reduced stress, which carries Parts II and III "
            "over.",
            "An earlier analysis [@cakstins2020] solved the steady state for a creep "
            "coefficient that varies as a power of the radius and for concentric uniform "
            "cylinders, and from the numbers observed that a uniform outer layer leaves the "
            "triaxiality within itself unchanged while graded ones change it. It left out "
            "the time before the steady state.",
            "Spindler's multiaxial ductility factor and its published constants "
            "[@spindler2004], and the uniform layer and the reading of the published crack "
            "depths from Parts II and III.",
        ),
        text(
            "The supporting results are stated in @sec:known and proved in Appendix A; the",
            "findings are stated and proved in @sec:results, and @sec:tube to @sec:cracking",
            "give their numbers. No creep test on a pressurised carburised tube was",
            "available, so nothing here is compared with one. R5, R6 and internal reports",
            "were not available: the work rests on public papers only.",
        ),
    ]
