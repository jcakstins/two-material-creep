"""Section 4: the published interrupted and sectioned tests."""

from __future__ import annotations

import tabard as tb

import figures
import tables
from context import Context
from facts import facts, span
from wording import count, sig, text


def section(paper: Context) -> list:
    n = paper.numbered
    results = paper.results
    f = facts(paper)
    study = results["cracking_against_strain"]
    tests = [test for row in study["rows"] for test in row["tests"]]
    full = f.full
    earlier = results["earlier_values"]
    return [
        "## Published tests: cracking against creep strain {#sec:cracking}",
        text(
            "Eaton-Mckay and co-authors pre-conditioned two casts of Type 316H steel in",
            "simulated reactor gas, by two treatments, and creep tested solid specimens of",
            "7 mm diameter at 550 °C [@eatonmckay2022]. The tests were interrupted at target",
            "creep strains and the specimens sectioned. For each they tabulate the creep",
            "strain at interruption, the duration, and the mean and the greatest depth of the",
            f"cracks found. @tbl:conditions and @fig:cracking summarise the {f.tests} tests",
            "with crack depths. The authors report that cracks were intergranular, that the",
            "mean depth grew with creep strain, and that no cracking beyond the oxide was",
            "seen on loading at the stresses used here.",
        ),
        tables.conditions(results),
        tb.figure(
            figures.cracking(results),
            caption=(
                "Crack depth as a fraction of the carburised depth, given in each heading, "
                "against creep strain at interruption [@eatonmckay2022]. Bars: the standard "
                "deviation of the crack depths in a specimen. Line: the fit of "
                "@tbl:conditions."
            ),
            label="fig:cracking",
        ),
        text(
            "**Cracking follows creep strain, not time.** Creep strain and duration rise",
            "together within a set of tests, so a correlation does not separate them. Pairs",
            f"of tests interrupted at the same strain do. There are {count(f.pairs)} such",
            "pairs on the same cast and treatment (@tbl:pairs). Their average creep rates",
            f"differ by factors of {span(f.rate_ratios)}, and their mean crack depths by",
            f"factors of {span(f.depth_ratios)}. The slower test has the deeper cracks in",
            f"{count(f.pairs_deeper_when_slower)} of the {count(f.pairs)}, so there is some",
            "effect of time or rate, but it is small beside the range of rates and beside",
            "the scatter of crack depths within one specimen, which is about half the mean.",
            "The plastic strain on loading, up to",
            f"{sig(max(t['loading_plastic_strain'] for t in tests), 2)} %, shows no",
            "consistent relation to crack depth: its rank correlation with the mean depth is",
            f"{span([row['rank_correlation_with_loading_strain'] for row in full])} in the",
            "three treatments with six or more tests.",
        ),
        tables.pairs(results),
        text(
            "**An effective ductility through the layer.** By",
            f"{n.name('measured')} the creep strain at interruption is the creep strain of",
            "every slice of the layer, to within the allowance. If a slice cracks when its",
            "creep strain reaches its ductility, the depth cracked at a given creep strain is",
            "the depth at which the ductility equals that strain. A straight line through",
            "creep strain against mean crack depth then reads",
            f"{span([row['strain_at_surface'] for row in full])} % at the surface, which is",
            "zero within the scatter, and",
            f"{span([row['strain_at_carburised_depth'] for row in full], 3)} % at the",
            "carburised depth, in the three treatments with six or more tests. The earliest",
            f"interruption, at {sig(f.earliest['creep_strain'], 2)} % creep strain, already",
            f"shows a mean crack depth of {1000 * f.earliest['mean_crack']:.0f} µm. A single",
            f"ductility for the whole layer, such as the {100 * earlier['layer_ductility']:g} %",
            "of the earlier estimate [@cakstins2020], sits in the middle of this range: it",
            "would have the layer intact below that strain and cracked through above it,",
            "where the tests show cracking that deepens steadily.",
        ),
        text(
            "This ductility is an effective one, for three reasons. A crack that has started",
            "at the surface concentrates stress ahead of itself, which bars in parallel leave",
            "out; the depth of a crack is then not only a matter of the local ductility. The",
            "allowance of the published loading is itself up to",
            f"{sig(max(f.precarburised), 1)} % strain (Part II), which matters most near the",
            "surface. And cracked slices shed their load, which this reading ignores. The",
            "creep rates of these tests fell below those of the cast as received even so",
            "(Part II).",
        ),
    ]
