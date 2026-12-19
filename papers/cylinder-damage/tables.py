"""The paper's tables. Each takes what it needs (results.json as loaded, the sources) and
returns a tabard table. Nothing is computed here beyond ratios and rounding."""

from __future__ import annotations

import tabard as tb

from facts import RATE_FREE, span
from sources import Sources
from wording import sig


def _table(rows: list[dict], caption: str, label: str):
    return tb.table(rows, caption=caption, label=label, markdown=True)


def _by_ratio(results: dict) -> dict[float, list[dict]]:
    grouped: dict[float, list[dict]] = {}
    for row in results["steady_state"]["rows"]:
        grouped.setdefault(row["radius_ratio"], []).append(row)
    return grouped


def tubes(results: dict):
    rows = []
    for ratio, group in _by_ratio(results).items():
        shapes = [shape for row in group for shape in row["by_shape"].values()]
        rows.append(
            {
                "Outer over inner radius": sig(ratio, 3),
                "Layer share of the wall (%)": span([100 * s["layer_share"] for s in shapes]),
                "Creep rate reduction": span([s["rate_reduction"] for s in shapes], 3),
                "Surface stress over tube without a layer": span(
                    [s["surface_stress_over_plain"] for s in shapes], 3
                ),
                "Bore stress over tube without a layer": span(
                    [s["bore_stress_over_plain"] for s in shapes], 3
                ),
                "Surface stress over uniform layer": span(
                    [s["surface_over_uniform"] for s in shapes], 3
                ),
            }
        )
    return _table(
        rows,
        "The steady state of a tube with a 3 mm wall and each of the four published layers on "
        "its outer surface, for three assumed shapes of the hardness profile. Stress is the "
        "von Mises stress. Ranges are over the layers and the shapes.",
        "tbl:tubes",
    )


def ductility(results: dict):
    rows = []
    for ratio, group in _by_ratio(results).items():
        shapes = [shape for row in group for shape in row["by_shape"].values()]
        rows.append(
            {
                "Outer over inner radius": sig(ratio, 3),
                "Bore, no layer": sig(group[0]["bore_triaxiality_plain"], 3),
                "Bore, with layer": span([s["bore_triaxiality"] for s in shapes], 3),
                "Carburised depth, no layer": span(
                    [s["depth_triaxiality_plain"] for s in shapes], 3
                ),
                "Carburised depth, with layer": span([s["depth_triaxiality"] for s in shapes], 3),
                "Factor at the bore": span([s["bore_factor"][RATE_FREE] for s in shapes], 3),
                "Factor at the carburised depth": span(
                    [s["depth_factor"][RATE_FREE] for s in shapes], 3
                ),
            }
        )
    surface = results["steady_state"]
    return _table(
        rows,
        "Triaxiality (mean stress over von Mises stress) in the steady state, and Spindler's "
        "factor with the constants for a ductility that does not depend on rate. At the outer "
        f"surface the triaxiality is {sig(surface['surface_triaxiality'], 3)} and the factor "
        f"{sig(surface['surface_factor'][RATE_FREE], 3)} in every case. Columns two to five "
        "are triaxialities.",
        "tbl:ductility",
    )


def factors(results: dict):
    steady = results["steady_state"]
    rows = []
    for name, (p, q) in steady["spindler"].items():
        shapes = [shape for row in steady["rows"] for shape in row["by_shape"].values()]
        rows.append(
            {
                "Constants": name[0].upper() + name[1:],
                "p": sig(p, 3),
                "q": sig(q, 3),
                "Factor at a free surface": sig(steady["surface_factor"][name], 3),
                "Factor at the carburised depth": span(
                    [s["depth_factor"][name] for s in shapes], 3
                ),
                "Surface over bore, no layer": span(
                    [row["surface_over_bore_damage_plain"][name] for row in steady["rows"]]
                ),
                "Surface over bore, with layer": span(
                    [s["surface_over_bore_damage"][name] for s in shapes]
                ),
            }
        )
    return _table(
        rows,
        "Spindler's multiaxial ductility factor at a free surface for three published sets of "
        "constants [@spindler2004], and the damage rate at the outer surface over that at the "
        "bore in the steady state: without a layer and with one ductility through the wall, "
        "and with a layer whose ductility is "
        f"{sig(steady['ductility_reduction'], 2)} times below the bulk's [@cakstins2020]. "
        "Ranges are over the tubes, the layers and the shapes.",
        "tbl:factors",
    )


def transient(results: dict):
    grouped: dict[tuple[float, bool], list[dict]] = {}
    for row in results["before_the_steady_state"]["rows"]:
        key = (row["radius_ratio"], row["strength_ratio"] > 1.0)
        grouped.setdefault(key, []).extend(row["cases"].values())
    rows = []
    for (ratio, layered), cases in grouped.items():
        assert all(case["surface_stress_never_falls"] for case in cases)
        rows.append(
            {
                "Outer over inner radius": sig(ratio, 3),
                "Layer": "with" if layered else "none",
                "Surface stress at the start (MPa)": f"{cases[0]['surface_stress_start']:.0f}",
                "Surface stress at the end (MPa)": span(
                    [case["surface_stress_end"] for case in cases], 3
                ),
                "Lag of the surface (% strain)": span(
                    [100 * case["surface_lag_end"] for case in cases]
                ),
                "Lag over stress gained / E": span(
                    [case["surface_lag_end"] / case["elastic_scale"] for case in cases], 3
                ),
                "Lowest triaxiality at the surface": sig(
                    min(case["surface_triaxiality_least"] for case in cases), 3
                ),
            }
        )
    before = results["before_the_steady_state"]
    strengths = sorted({r["strength_ratio"] for r in before["rows"] if r["strength_ratio"] > 1.0})
    return _table(
        rows,
        "Before the steady state, by the solver: a tube with a 3 mm wall, loaded elastically, "
        f"without a layer and with a uniform layer {1000 * before['depth']:.0f} µm deep on its "
        f"outer surface, {sig(strengths[0], 3)} to {sig(strengths[-1], 3)} times as strong in "
        "creep as the bulk. The pressure gives the tube without a layer a von Mises stress of "
        f"{before['reference_stress']:.0f} MPa at its surface in the steady state. Lag: what "
        "the diameter records by @eq:record less the equivalent creep strain of the outermost "
        "ring, at the end. With a layer, the ranges are over three strengths and over a layer "
        "present at loading and layers that harden while the surface creeps by 0.1 % and by "
        "1 %.",
        "tbl:transient",
    )


def tube_cracking(results: dict):
    grouped: dict[str, list[dict]] = {}
    for row in results["cracking_in_a_tube"]["rows"]:
        grouped.setdefault(row["condition"], []).append(row)
    rows = []
    for condition, group in grouped.items():
        entry = {
            "Cast and treatment": condition,
            "Uniaxial creep strain (%)": sig(group[0]["uniaxial_strain"], 3),
        }
        for name in group[0]["hoop_strain"]:
            entry[f"Hoop strain, {name} (%)"] = span([row["hoop_strain"][name] for row in group])
        rows.append(entry)
    return _table(
        rows,
        "The creep strain at which the mean crack reaches the carburised depth: in the "
        "uniaxial tests (Part III), and what that would be as hoop creep strain of the outer "
        "surface of a tube, by @eq:tube with each set of Spindler's constants. Ranges are over "
        "the three tubes. A prediction that no test was available to check.",
        "tbl:cracking",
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
        (
            "Finite-element solver",
            "No general-purpose one. The solver for the time before the steady state is "
            "written here: one displacement per ring edge, in the radius only",
        ),
        ("Repository", repository.url or "Not yet published"),
        ("Commit of the sources", commit),
    ]
    return _table(
        [{"Item": item, "Version or location": value} for item, value in rows],
        "Software versions and the location of the sources.",
        "tbl:versions",
    )
