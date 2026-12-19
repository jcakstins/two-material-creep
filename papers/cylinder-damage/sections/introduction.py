"""Section 1: the question and what is found."""

from __future__ import annotations

from context import Context
from facts import RATE_FREE, facts
from wording import sig, steps, text


def section(paper: Context) -> list:
    n = paper.numbered
    f = facts(paper)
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
            "triaxiality of the stress rises [@spindler2004].",
        ),
        text(
            "An earlier analysis [@cakstins2020] solved the steady state of a pressurised",
            "cylinder for a creep coefficient that varies as a power of the radius and for",
            "concentric uniform cylinders, and from the numbers observed that a uniform outer",
            "layer leaves the triaxiality within itself unchanged while graded ones change",
            "it, and that all profiles agree for thin walls. It left out the time before the",
            "steady state. This part asks three questions.",
        ),
        steps(
            "Which results of Parts II and III carry over to a pressurised wall, and in what form?",
            "What does a harder layer do to the triaxiality, and so to the multiaxial "
            "ductility, at the surface and within itself?",
            "How far is the layer from the steady state while it is being reached, and does "
            "it matter whether the layer is there at loading or forms under pressure?",
        ),
        text(
            f"On the first, {n.name('steady')} gives the steady state for any variation of",
            "creep strength with radius, and shows that the wall is a set of bars in parallel",
            "in a reduced stress. The equivalent uniform layer of Part II follows",
            f"({n.name('uniform')}), and {n.name('surface-strain')} is the counterpart of the",
            "strain result of Part III: the diameter records the creep strain rate at every",
            f"depth. On the second, {n.name('stress-state')} and {n.name('layer-triaxiality')}",
            "give the answer in closed form: at a surface with no pressure on it the layer",
            "changes nothing, the ductility factor there is",
            f"{sig(f.surface_factor[RATE_FREE], 2)} for the constants that go with a",
            "ductility that does not depend on rate, and within itself a graded layer lowers",
            "the triaxiality slightly. The earlier observations are these two statements. On",
            "the third, a solver for the time before the steady state gives the size of the",
            "lag (@sec:transient).",
        ),
        text(
            "Steady creep of cylinders with graded properties has a literature of its own,",
            "which was not reviewed for this part: no claim is made that the steady-state",
            "formula is new. What is added is the machine check, the reading as bars in",
            "parallel that carries Parts II and III over, and the consequences for damage at",
            "a carburised surface. No creep test on a pressurised carburised tube was",
            "available, so nothing here is compared with one. R5, R6 and internal reports",
            "were not available: the work rests on public papers only.",
        ),
    ]
