"""Section 6: what the results mean, their limits, and what comes next."""

from __future__ import annotations

from context import Context
from wording import bullets, count, steps, text


def section(paper: Context) -> list:
    n = paper.numbered
    return [
        "## What the results mean {#sec:meaning}",
        text(
            "**For the steady-state solutions.** Steady-state solutions for a carburised",
            "section have been judged of limited direct use, because finite-element models",
            "take $10^4$ to $10^5$ hours to redistribute and damage can start before",
            "they finish [@cakstins2020]. In the two-bar model that can be sharpened. The",
            "time the redistribution takes does not matter to the creep strain; what matters",
            "is the redistribution allowance $a^*$, an elastic quantity fixed by the stresses",
            "at the start of the dwell and in the steady state. A steady creep strain after a",
            "redistribution time, added to a transient strain before it, is replaced by",
            "$dot(epsilon)^* t <= c <= dot(epsilon)^* t + a^*$ for the bar that sheds stress",
            f"({n.name('strain-bound')}).",
        ),
        text(
            "**For an assessment of a two-material section.** The model suggests an order of",
            "work, given here as what the theorems support and not as a proposed change to",
            "any procedure:",
        ),
        steps(
            "Find the steady-state stresses of the two materials. They need both creep laws.",
            "Find the stresses at the start of the dwell, with the plasticity of loading. "
            "This step decides which material sheds stress and how much.",
            f"For the material that sheds stress, take the steady creep strain plus $a^*$ "
            f"({n.name('strain-bound')}), or integrate @eq:single "
            f"from the start stress towards the steady-state stress with the elastic follow-up "
            f"factor ({n.name('upper-bound')}). Both are upper bounds.",
            "For the material that gains stress, the steady creep strain is itself an upper bound.",
        ),
        text(
            "For a section in more than two materials, or a graded one cut into slices, the",
            f"third and fourth steps become one: by {n.name('many-bars')} every creep strain is",
            "within the spread of the elastic over-strains of the steady-state line, and that",
            "spread needs only the two sets of stresses of the first two steps.",
        ),
        text(
            "For carburised Type 316H the published tests put numbers on the first two steps",
            "and leave their difference open. In the steady state the heavier-treated layer",
            "carries about twice the stress of the bulk (@sec:tests). After plastic loading",
            "it also carries about twice the stress of the bulk (@tbl:data). The transient is",
            "the difference of the two, by @eq:thin, and the published values allow either",
            "sign (@sec:numbers). In this model the layer never accumulates less creep",
            "strain than the steady state says by more than $a^*$. The lower creep strain in",
            "the layer that the newsletter reports from the modelling of creep-fatigue tests",
            "[@r5r6news56] is in the direction of a layer that is stronger in creep than in",
            "tension, relative to the bulk; whether that or the cyclic loading, which this",
            "monotonic model does not contain, is the cause cannot be said from here.",
        ),
        "## Limits {#sec:limits}",
        bullets(
            "*The model.* Bars under uniaxial stress: two uniform ones, or the slices of a "
            "layer graded by an assumed hardness profile. A real layer sits on a curved "
            "surface and is under multiaxial stress, and how its creep strength varies with "
            "depth has not been measured in the sources used. Primary creep, tertiary creep "
            "and cracking of the layer are "
            "left out; the published tests report cracks in the layer by 0.5 % creep strain "
            "[@eatonmckay2022], after which the layer no longer carries its share. Loading is "
            "monotonic. Temperature is uniform and oxidation is ignored.",
            f"*The theorems.* The relation between the stress and the two creep strains in "
            f"{n.name('reduction')} uses equilibrium and compatibility only, so it holds for "
            f"any creep behaviour, primary creep included; the bounds built on it do not "
            f"extend so freely. {n.name('reduction')} to {n.name('partner')}, "
            f"{n.name('strain-bound')} and {n.name('upper-bound')} need creep laws "
            f"that depend on stress alone and do not decrease with it. {n.name('norton')} and "
            f"{n.name('displacement')} need Norton creep with one exponent in both bars, and "
            f"{n.name('graded-steady')} in every bar. {n.name('many-bars')} needs creep laws "
            "that do not decrease with stress and a steady state for the load; it does not "
            "show that the steady state is approached. The slices are a finite number of "
            "bars; no statement is made for a continuous profile. Parts marked in Appendix B "
            "are not in Lean.",
            "*The data.* Everything measured comes from one published paper: "
            f"{count(len(paper.results['published_tests']['rows']))} creep tests on carburised "
            "specimens of one cast, each condition and stress tested once, two more on a "
            "second cast, and two hardness values per condition with the profile between them "
            "assumed. The creep strength, the tensile curve and the modulus of the layer are "
            "not published in what was read and are varied as ratios. The paper with the "
            "measured hardness profiles, and the conference paper understood to hold the "
            "layer properties used by the plant operator, were not available. The earlier "
            "creep-rate ratio is known only through the thesis, from a report that is not "
            "public.",
            "*The literature.* R5, R6 and R66 are proprietary and were not consulted; "
            "everything said about assessment practice comes from public papers and the "
            "public newsletter. The search for earlier statements of these results covered "
            "open literature from 2019 to 2026 and the papers cited here. Textbooks on creep "
            "of structures were not available and may contain the matching condition or "
            "bounds of this kind. The paper to which the thesis attributes the two-bar "
            "solution [@hyde1996] was not read; it is cited on the thesis's authority. Earlier "
            "work on the time and the strain of redistribution in creeping structures, "
            "notably by Calladine and by Ainsworth, is known to this work only from "
            "secondary descriptions and is not cited. The bound for many bars was not "
            "searched for separately; classical bounding theorems for the deformation of "
            "creeping structures, associated with Leckie, Martin and Ponter, are known to "
            "this work by name only and may contain it. "
            "Analytical modelling of carburised specimens exists at the plant operator "
            "[@r5r6news56] and was not found in public. *Not found* is the strongest claim of "
            "novelty made here.",
        ),
        "## Next steps {#sec:next}",
        text(
            "Three extensions are planned, each with the same combination of computer",
            "algebra, machine-checked proof, numerical solution and comparison with tests.",
            "First, cyclic loading with plasticity in both bars: the stress at the start of",
            "each dwell, shakedown and ratchetting, which is where weldments and the",
            "creep-fatigue tests on carburised specimens belong. Second, thin- and",
            "thick-walled cylinders with a layer, for which the thesis has steady-state",
            "solutions [@cakstins2020] and the question is again the time before the steady",
            "state. Third,",
            "measured hardness profiles in place of the assumed ones of @sec:graded, and",
            "finite-element analysis where closed forms run out.",
        ),
        "## Conclusions {#sec:conclusions}",
        steps(
            f"The creep strain of each bar stays within the redistribution allowance "
            f"$a^* = Z (sigma(0) - sigma^*) \\/ E$ of the steady-state line at every instant, "
            f"whether or not the redistribution is complete ({n.name('strain-bound')}).",
            f"For any number of bars, every creep strain, the total strain and every stress "
            f"stay within the spread of the elastic over-strains at the start "
            f"({n.name('many-bars')}); for two bars the spread is $a^*$.",
            f"For the bar that sheds stress the single-point equation with primary load, "
            f"aimed at the bar's steady-state stress, is an upper bound on stress, creep "
            f"strain and damage ({n.name('upper-bound')}).",
            f"For Norton creep with one exponent, a uniform layer with the area mean of the "
            f"creep strength reproduces the steady creep rate and the load carried by a "
            f"graded layer exactly, and loses the stress within the layer, which is higher "
            f"at the surface by the ratio of the peak strength to the mean "
            f"({n.name('uniform-equivalent')}). A uniform layer with the mean creep "
            f"coefficient is always weaker than that, and one with the mean rate reduction "
            f"always stronger ({n.name('other-averages')}).",
            "Read through the steady state, the published creep rates of the more heavily "
            "carburised specimens need a layer about twice as strong in creep as the bulk. "
            "Its published hardness and proof stress say the same. An earlier creep-rate "
            "ratio from a hollow specimen is far lower and does not account for those tests.",
            "A graded layer whose creep strength is proportional to its measured hardness "
            "explains most of the reduction in the more heavily carburised specimens of one "
            "cast with nothing fitted, and not the reduction in the thinnest layer or in the "
            "second cast. No single relation between hardness and creep strength fits all "
            "the data.",
            "After plastic loading the layer sheds stress if it is stronger in tension than "
            "in creep, relative to the bulk, and gains stress otherwise; for a thin layer the "
            "allowance is the elastic strain of the mean stress times the difference of the "
            "two ratios. The published values allow either sign.",
            f"These rest on two known results of the model: the stress of each bar obeys the "
            f"single-point relaxation equation with the elastic follow-up factor, where the "
            f"partner's creep changes the creep law and nothing else ({n.name('reduction')}), "
            f"and each stress moves one way ({n.name('one-way')}).",
        ),
    ]
