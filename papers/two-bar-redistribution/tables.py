"""The paper's tables. Each takes what it needs (results.json as loaded, the sources) and
returns a tabard table. Nothing is computed here beyond ratios and rounding."""

from __future__ import annotations

import tabard as tb

from sources import Sources
from two_material_creep import carburised_316h as steel
from wording import hours, sig


def _percent(strain: float, digits: int = 2) -> str:
    return sig(100.0 * strain, digits)


def _table(rows: list[dict], caption: str, label: str):
    return tb.table(rows, caption=caption, label=label, markdown=True)


def data():
    low, high = steel.LAYER_MODULUS_RANGE
    slow, slower = steel.CREEP_RATE_REDUCTION_RANGE
    bulk, layer = steel.BULK_TENSILE, steel.LAYER_TENSILE
    rows = [
        (
            "Young's modulus",
            f"{steel.BULK_MODULUS / 1e3:.0f} GPa",
            f"{steel.LAYER_MODULUS / 1e3:.0f} GPa ({low / 1e3:.0f} to {high / 1e3:.0f})",
        ),
        (
            "Creep rate, $A sigma^n$",
            f"$n = {steel.CREEP_EXPONENT}$, $A = 8.876 times 10^(-35)$ per second (MPa)",
            f"Same $n$; $A$ lower by a factor of {steel.CREEP_RATE_REDUCTION:.0f} "
            f"({slow} to {slower})",
        ),
        (
            "Creep ductility",
            f"{100 * steel.BULK_DUCTILITY:.1f} %",
            f"{100 * steel.LAYER_DUCTILITY:.2f} %",
        ),
        (
            "Tensile curve, plastic strain",
            f"$(sigma \\/ {bulk.strength})^({bulk.exponent:.2f})$",
            f"$(sigma \\/ {layer.strength:.0f})^({layer.exponent:.2f})$",
        ),
    ]
    return _table(
        [{"Property": p, "Bulk (bar 1)": b, "Carburised layer (bar 2)": c} for p, b, c in rows],
        "Properties at 550 °C used in @sec:numbers, all from the thesis [@cakstins2020], which "
        "attributes the layer values to a report that is not public. Ranges in brackets are "
        "those of the thesis's parametric study. The bulk ductility is the layer's times the "
        "thesis's reduction factor of 3.5.",
        "tbl:data",
    )


def matching(results: dict):
    rows = [
        {
            "Layer modulus (GPa)": f"{row['layer_modulus'] / 1e3:.0f}",
            "Creep-rate ratio": f"{row['creep_rate_reduction']:g}",
            "Modulus ratio": sig(row["modulus_ratio"]),
            "Matching ratio": sig(row["matching_ratio"]),
            "Layer start / steady stress": sig(row["start_over_steady_layer"]),
            "The layer": "sheds" if row["start_over_steady_layer"] > 1.0 else "gains",
        }
        for row in results["matching"]["rows"]
    ]
    return _table(
        rows,
        "Elastic loading over the ranges of the two layer properties: the ratio of the moduli "
        "against the matching ratio that leaves nothing to redistribute, and the layer's "
        "elastic stress as a fraction of its steady-state stress "
        f"({100 * results['matching']['layer_share']:.0f} % layer).",
        "tbl:matching",
    )


def plastic(results: dict):
    rows = []
    for row in results["cases"]["rows"]:
        if row["loading"] != "plastic":
            continue
        layer, bulk = row["life"][1], row["life"][0]
        rows.append(
            {
                "Mean stress (MPa)": f"{row['load']:.0f}",
                "Layer share (%)": f"{100 * row['layer_share']:g}",
                "Loading strain (%)": _percent(row["loading_strain"]),
                "Layer stress, start (MPa)": f"{row['start_stresses'][1]:.0f}",
                "Layer stress, steady (MPa)": f"{row['steady_stresses'][1]:.0f}",
                "Allowance (%)": _percent(row["allowance"]),
                "Time constant (h)": hours(float(sig(row["time_constant"], 2))),
                "Layer life ratio": f"{layer['two_bar'] / layer['steady_estimate']:.2f}",
                "Bulk life ratio": f"{bulk['two_bar'] / bulk['steady_estimate']:.2f}",
            }
        )
    return _table(
        rows,
        "Plastic loading. The start stress of the layer, its steady-state stress, the "
        "redistribution allowance, the time constant, and the time for each bar to reach its "
        "creep ductility as a ratio to the steady-state estimate.",
        "tbl:plastic",
    )


def published(results: dict):
    rows = [
        {
            "Layer depth (mm)": f"{row['carburised_depth']:g}",
            "Stress (MPa)": f"{row['stress']:.0f}",
            "Measured reduction": sig(row["measured_reduction"]),
            "Two-bar reduction": sig(row["two_bar_reduction"]),
            "Layer stress needed (MPa)": f"{float(sig(row['layer_stress_needed'])):.0f}",
            "Reduction, layer at proof stress": sig(row["reduction_with_layer_at_proof"], 2),
            "Depth needed (mm)": sig(row["carburised_depth_needed"], 2),
        }
        for row in results["published_tests"]["rows"]
    ]
    return _table(
        rows,
        "Published minimum creep rates of pre-carburised specimens [@eatonmckay2022] as a "
        "reduction on the fitted rate of the same cast as received, against the two-bar "
        "steady state. The deeper layer is from 3000 hours at 600 °C, the shallow one from "
        "8000 hours at 550 °C.",
        "tbl:published",
    )


def sensitivity(results: dict):
    rows = [
        {
            "Layer proof stress (MPa)": f"{row['layer_proof_stress']:.0f}",
            "Creep strength ratio": sig(row["creep_strength_ratio"]),
            "Creep-rate ratio": hours(float(sig(row["creep_rate_reduction"], 2))),
            "Layer stress, start (MPa)": f"{row['start_stresses'][1]:.0f}",
            "Layer stress, steady (MPa)": f"{row['steady_stresses'][1]:.0f}",
            "Layer over-strain (%)": f"{round(100 * row['layer_over_strain'], 2) + 0.0:.2f}",
            "Layer life ratio": f"{row['layer_life_over_steady']:.2f}",
            "Bulk life ratio": f"{row['bulk_life_over_steady']:.2f}",
        }
        for row in results["sensitivity"]["rows"]
    ]
    study = results["sensitivity"]
    return _table(
        rows,
        f"Plastic loading of a {100 * study['layer_share']:.0f} % layer to "
        f"{study['load']:.0f} MPa with the layer's tensile strength and creep strength varied. "
        "The creep strength ratio is the layer's stress over the bulk's at one creep rate; the "
        "first row of each block is the thesis value. The over-strain is the layer's allowance "
        "with its sign: negative when the layer starts below its steady-state stress.",
        "tbl:sensitivity",
    )


def graded(results: dict):
    def span(values: list[float], digits: int = 3) -> str:
        low, high = sig(min(values), digits), sig(max(values), digits)
        return low if low == high else f"{low} to {high}"

    rows = []
    for row in results["graded_layer"]["rows"]:
        shapes = row["by_shape"].values()
        rows.append(
            {
                "Cast and treatment": row["condition"],
                "Peak / bulk hardness": sig(row["hardness_ratio"]),
                "Depth (mm)": f"{row['carburised_depth']:g}",
                "Tests": f"{row['tests']}",
                "Measured reduction": span(row["measured_reduction"]),
                "Uniform layer": sig(row["uniform_layer_reduction"]),
                "Graded, strength as hardness": span([s["reduction"] for s in shapes]),
                "Power of hardness needed": span([p for s in shapes for p in s["power_needed"]], 2),
            }
        )
    for row, name in zip(
        rows, ("High Mn, 600 °C", "High Mn, 550 °C", "Low Mn, 600 °C"), strict=True
    ):
        row["Cast and treatment"] = name
    return _table(
        rows,
        "Reduction of the minimum creep rate by pre-carburisation [@eatonmckay2022]: measured, "
        "from the uniform layer of @sec:tests, and from a graded layer whose creep strength is "
        "proportional to its hardness. The treatments are 3000 hours at 600 °C and 8000 hours "
        "at 550 °C. Ranges in the last two columns are over three assumed "
        "profile shapes and, in the last, over the tests. The Low Mn row rests on one "
        "as-received test and a borrowed exponent.",
        "tbl:graded",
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
