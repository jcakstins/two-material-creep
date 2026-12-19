"""The paper's tables. Each takes what it needs (results.json as loaded, the sources) and
returns a tabard table. Nothing is computed here beyond ratios and rounding."""

from __future__ import annotations

import tabard as tb

from sources import Sources
from wording import hours, sig


def _table(rows: list[dict], caption: str, label: str):
    return tb.table(rows, caption=caption, label=label, markdown=True)


def _span(values, digits: int = 2) -> str:
    low, high = sig(min(values), digits), sig(max(values), digits)
    return low if low == high else f"{low} to {high}"


def conditions(results: dict):
    rows = []
    for row in results["cracking_against_strain"]["rows"]:
        tests = row["tests"]
        rows.append(
            {
                "Cast and treatment": row["condition"],
                "Carburised depth (µm)": f"{1000 * row['carburised_depth']:.0f}",
                "Tests": f"{len(tests)}",
                "Creep strain (%)": _span([t["creep_strain"] for t in tests]),
                "Mean crack depth (µm)": (
                    f"{1000 * min(t['mean_crack'] for t in tests):.0f} to "
                    f"{1000 * max(t['mean_crack'] for t in tests):.0f}"
                ),
                "Strain at the surface (%)": f"{row['strain_at_surface']:.2f}".replace(
                    "-", "\u2212"
                ),
                "Strain at the carburised depth (%)": f"{row['strain_at_carburised_depth']:.2f}",
            }
        )
    return _table(
        rows,
        "The interrupted and sectioned creep tests at 550 °C [@eatonmckay2022], and the "
        "straight line fitted here to creep strain against mean crack depth, read at the "
        "surface and at the carburised depth. The third row has three tests.",
        "tbl:conditions",
    )


def pairs(results: dict):
    rows = []
    for row in results["cracking_against_strain"]["rows"]:
        for pair in row["same_strain_pairs"]:
            rows.append(
                {
                    "Cast and treatment": row["condition"],
                    "Creep strain (%)": sig(pair["creep_strain"], 2),
                    "Stress (MPa)": " / ".join(f"{s:.0f}" for s in pair["stresses"]),
                    "Duration (h)": " / ".join(hours(h) for h in pair["hours"]),
                    "Faster over slower rate": sig(pair["rate_ratio"], 2),
                    "Slower over faster crack depth": f"{pair['depth_ratio']:.2f}",
                }
            )
    return _table(
        rows,
        "Pairs of tests on the same cast and treatment that were interrupted at the same "
        "creep strain, faster test first: the ratio of their average creep rates and the "
        "ratio of their mean crack depths.",
        "tbl:pairs",
    )


def stress_modified(results: dict):
    study = results["stress_modified_ductility"]
    rows = []
    for shape, row in study["by_shape"].items():
        exponents = row["stress_exponent_from_cracking"]
        full = [value for name, value in exponents.items() if "High Mn, 8000" not in name]
        low, high = row["observed_over_predicted_range"]
        rows.append(
            {
                "Assumed profile": shape,
                "Observed over predicted: median": sig(row["observed_over_predicted_median"], 2),
                "range": f"{sig(low, 2)} to {sig(high, 2)}",
                "Scatter factor": sig(row["scatter_factor"], 2),
                "Trend with creep rate": sig(row["trend_with_rate"], 2).replace("-", "\u2212"),
                "Stress exponent from the cracking": _span(full),
            }
        )
    return _table(
        rows,
        "The published stress-modified ductility of another cast [@spindler2006] at the local "
        "stress of the layer, against the creep strain at which the mean crack reached that "
        "depth, for the 23 tests. Nothing is fitted. Scatter factor: the exponential of the "
        "standard deviation of the logarithm. Trend: slope of the logarithm of observed "
        "over predicted against the logarithm of the average creep rate. Last column: for "
        "the three treatments with six or more tests.",
        "tbl:smde",
    )


def service(results: dict):
    rows = []
    for row in results["carburised_in_service"]["rows"]:
        reached = {sig(100 * lag["largest"], 2) for lag in row["lag"].values()}
        assert len(reached) == 1, "the three rates of hardening give one lag"
        rows.append(
            {
                "Mean stress (MPa)": f"{row['load']:.0f}",
                "Strength ratio of the layer": sig(row["strength_ratio"], 3),
                "Final stress of the layer (MPa)": f"{row['layer_steady_stress']:.0f}",
                "Bound on the lag (% strain)": sig(100 * row["lag_bound"], 2),
                "Lag reached in the solver (% strain)": reached.pop(),
            }
        )
    return _table(
        rows,
        "A layer that hardens under load: the amount by which its creep strain ends below "
        "that of the specimen, for three rates of hardening. The layer has the share of the "
        "heavier High Mn treatment and "
        "both parts have the modulus of the cast as received.",
        "tbl:service",
    )


def versions(sources: Sources):
    repository = sources.repository
    if repository.commit is None:
        commit = "Not recorded: this copy was built outside a git checkout"
    else:
        commit = f"`{repository.commit}`" + (
            " plus uncommitted changes" if repository.modified else ""
        )
    v = sources.versions
    rows = [
        ("Proof assistant", f"Lean 4, version {v['lean']}"),
        ("Mathematical library", f"Mathlib, commit `{v['mathlib']}`"),
        (
            "Earlier development",
            f"CreepLean, github.com/jcakstins/creep-lean, commit `{v['creep_lean']}`",
        ),
        ("Computer algebra", f"SymPy {v['sympy']}"),
        (
            "Differential equation solver",
            f"LSODA through `solve_ivp` of SciPy {v['scipy']}, with NumPy {v['numpy']} and "
            f"Python {v['python']}",
        ),
        ("Finite-element solver", "None. No finite-element analysis is used in this paper"),
        ("Repository", repository.url or "Not yet published"),
        ("Commit of the sources", commit),
    ]
    return _table(
        [{"Item": item, "Version or location": value} for item, value in rows],
        "Software versions and the location of the sources.",
        "tbl:versions",
    )


def sideways(results: dict):
    study = results["sideways_stress"]
    chosen = "ductility does not depend on rate"
    rows = []
    for case in study["rows"][0]["cases"]:
        found = [row["cases"][case] for row in study["rows"]]
        rows.append(
            {
                "Start of the dwell": case[0].upper() + case[1:],
                "Hoop stress at the surface, lowest (MPa)": _span(
                    [c["surface_hoop_lowest"] for c in found]
                ),
                "Over the axial stress carried": _span(
                    [c["hoop_over_axial_carried"] for c in found]
                ),
                "Triaxiality at the surface, lowest": _span(
                    [c["surface_triaxiality_lowest"] for c in found]
                ),
                "Triaxiality on the axis, highest": _span(
                    [c["axis_triaxiality_highest"] for c in found], 3
                ),
                "Damage at the surface": _span(
                    [c["damage_over_uniaxial"][chosen]["surface"] for c in found]
                ),
            }
        )
    return _table(
        rows,
        "Radial and hoop stress in the 7 mm test bar with the four published layers, graded "
        f"by hardness in three assumed shapes, held at {study['load']:.0f} MPa until the "
        f"specimen has crept {100 * study['dwell_strain']:g} %. Triaxiality and damage are "
        "ratios to uniaxial tension; the damage is by ductility exhaustion with Spindler's "
        "factor for a ductility that does not depend on rate. The axial stress carried is "
        "that of the surface above that of the axis at the same instant.",
        "tbl:sideways",
    )
