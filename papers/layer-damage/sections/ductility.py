"""Section 5: a published stress-modified ductility at the local stress of the layer."""

from __future__ import annotations

import tables
from context import Context
from facts import facts, span
from wording import sig, text


def section(paper: Context) -> list:
    n = paper.numbered
    results = paper.results
    f = facts(paper)
    study = results["stress_modified_ductility"]
    shapes = list(study["by_shape"].values())
    exponents = [
        value
        for shape in shapes
        for name, value in shape["stress_exponent_from_cracking"].items()
        if "High Mn, 8000" not in name
    ]
    lows = [shape["observed_over_predicted_range"][0] for shape in shapes]
    highs = [shape["observed_over_predicted_range"][1] for shape in shapes]
    return [
        "## A published ductility at the local stress {#sec:ductility}",
        text(
            f"{n.name('stress-modified')} says how a ductility that falls with stress should",
            "vary through a layer whose strength varies. Spindler fitted the stress-modified",
            "form to creep tests on another cast of Type 316H at 570 to 700 °C, with a rate",
            f"exponent $n_1$ of {sig(study['rate_exponent'], 2)} and a stress exponent $m_1$",
            f"of {sig(study['stress_exponent'], 3)} [@spindler2006]. Here that fit is",
            "evaluated for each test at the local stress of the layer at the mean crack",
            "depth, with its own temperature term taken down to 550 °C, the average creep",
            "rate of the test, and a creep strength proportional to hardness with three",
            "assumed shapes of the hardness profile, as in Part II. Nothing is fitted. The",
            "prediction is compared with the creep strain at interruption (@tbl:smde).",
        ),
        tables.stress_modified(results),
        text(
            "The median of observed over predicted is",
            f"{span([shape['observed_over_predicted_median'] for shape in shapes])}, so the",
            "level is right to within a factor of about two for a fit made on another cast at",
            "higher temperatures. The scatter is a factor of about",
            f"{sig(max(shape['scatter_factor'] for shape in shapes), 1)}, and single tests",
            f"range from {sig(min(lows), 1)} to {sig(max(highs), 2)}. Most of that scatter is",
            "a trend with creep rate: the fit predicts a ductility that rises steeply with",
            "rate, and the cracking, which hardly depends on rate (@tbl:pairs), does not",
            "follow it. The stress dependence fares better. The exponent that the cracking",
            "itself gives, from creep strain against local strength at the crack depth, is",
            f"{span(exponents)} in the three treatments with six or more tests, about the",
            f"published {sig(study['stress_exponent'], 2)}. On this evidence the fall of",
            "ductility towards the surface is of the size that the higher stress there",
            "would give, and the layer behaves as if on a lower shelf in creep rate. Both",
            "statements rest on the assumed proportion between creep strength and hardness",
            "and on assumed profile shapes.",
        ),
        text(
            "**What a uniform layer understates.** With the published stress exponent and a",
            "creep strength that follows hardness, the damage rate at the surface is",
            f"{span(f.surface_factors)} times that of the uniform layer with the mean",
            f"strength ({n.name('stress-modified')}, part ii), over the four treatments and",
            "the three profile shapes.",
        ),
    ]
