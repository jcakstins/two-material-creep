"""The paper's tables. Each takes what it needs (results.json as loaded, the sources) and
returns a tabard table. Nothing is computed here beyond ratios and rounding."""

from __future__ import annotations

import tabard as tb

from sources import Sources
from wording import hours, sig


def _percent(strain: float, digits: int = 2) -> str:
    return sig(100.0 * strain, digits)


def _table(rows: list[dict], caption: str, label: str):
    return tb.table(rows, caption=caption, label=label, markdown=True)


def data(results: dict):
    study = results["published_tests"]
    deep = study["specimen_proof_stress"]
    low, high = (sig(value, 2) for value in deep["tensile_ratio_range"])
    conditions = {row["condition"]: row for row in study["rows"]}
    hardness = " and ".join(sig(row["hardness_ratio"]) for row in conditions.values())
    depths = " and ".join(f"{1000 * row['carburised_depth']:.0f}" for row in conditions.values())
    rows = [
        ("Young's modulus, as received", f"{study['modulus_as_received'] / 1e3:.0f} GPa"),
        ("0.2 % proof stress, as received", f"{study['proof_stress_as_received']:.0f} MPa"),
        (
            "Creep rate, as received",
            f"$A sigma^n$ with $n = {sig(study['fitted_exponent'])}$, fitted here to "
            f"{study['as_received_tests']} published rates",
        ),
        ("0.2 % proof stress of the layer", f"{study['layer_proof_stress']:.0f} MPa"),
        ("Carburised depth", f"{depths} µm for the two treatments"),
        ("Peak hardness of the layer over bulk hardness", hardness),
        (
            "0.2 % proof stress of the carburised specimens",
            f"{deep['measured'][0]:.0f} to {deep['measured'][1]:.0f} MPa after the heavier "
            f"treatment; a tensile ratio of {sig(deep['tensile_ratio'], 2)} ({low} to {high})",
        ),
    ]
    return _table(
        [{"Quantity at 550 °C": name, "Published value": value} for name, value in rows],
        "Values used, all from the published tests on the High Mn cast [@eatonmckay2022]. The "
        "tensile ratio in the last row is this paper's reading of the specimens' proof stress, "
        "assuming that the bulk is unchanged by the treatment. The creep strength, the "
        "tensile curve and the modulus of the layer are not among the published values and "
        "are varied.",
        "tbl:data",
    )


def elastic(results: dict):
    rows = [
        {
            "Modulus ratio": f"{row['modulus_ratio']:g}",
            "Creep strength ratio": sig(row["strength_ratio"]),
            "Layer start / steady stress": sig(row["start_over_steady_layer"], 2),
            "Layer over-strain (%)": f"{100 * row['layer_over_strain']:.2f}",
        }
        for row in results["elastic"]["rows"]
    ]
    study = results["elastic"]
    return _table(
        rows,
        f"Elastic loading of the {100 * study['layer_share']:.1f} % layer to "
        f"{study['load']:.0f} MPa: the layer's elastic stress as a fraction of its steady-state "
        "stress, and its over-strain (negative: the layer starts below its steady-state stress "
        "and gains stress). The first creep strength ratio is the earlier value; the other two "
        "span what the published tests need.",
        "tbl:matching",
    )


def plastic(results: dict):
    study = results["cases"]
    rows = []
    for row in study["rows"]:
        if row["load"] != 240.0 or row["layer_share"] < 0.05:
            continue
        rows.append(
            {
                "Tensile ratio": sig(row["tensile_ratio"]),
                "Creep strength ratio": sig(row["strength_ratio"]),
                "Layer stress, start (MPa)": f"{row['start_stresses'][1]:.0f}",
                "Layer stress, steady (MPa)": f"{row['steady_stresses'][1]:.0f}",
                "Layer over-strain (%)": f"{100 * row['layer_over_strain']:.2f}",
                "Thin-layer estimate (%)": f"{100 * row['thin_layer_estimate']:.2f}",
                "Time constant (h)": hours(float(sig(row["time_constant"], 2))),
                "Time to 0.5 % in the layer": f"{row['time_to_cracking_strain_over_steady']:.2f}",
            }
        )
    return _table(
        rows,
        "Plastic loading of the 7.7 % layer to 240 MPa. The over-strain is the redistribution "
        "allowance with its sign: positive when the layer starts above its steady-state stress "
        "and sheds. The thin-layer estimate is @eq:thin. The last column is the time for the "
        "layer's creep strain to reach 0.5 %, as a ratio to the steady-state estimate. The "
        "first creep strength ratio is the earlier value; the other two span what the "
        "published tests need.",
        "tbl:plastic",
    )


def published(results: dict):
    rows = [
        {
            "Layer depth (mm)": f"{row['carburised_depth']:g}",
            "Stress (MPa)": f"{row['stress']:.0f}",
            "Measured reduction": sig(row["measured_reduction"]),
            "Creep strength ratio needed": sig(row["strength_ratio_needed"]),
            "Layer stress needed (MPa)": f"{float(sig(row['layer_stress_needed'])):.0f}",
            "Reduction, layer at proof stress": sig(row["reduction_with_layer_at_proof"], 2),
            "Reduction, earlier ratio": sig(row["reduction_with_earlier_ratio"]),
        }
        for row in results["published_tests"]["rows"]
    ]
    return _table(
        rows,
        "Published minimum creep rates of pre-carburised specimens [@eatonmckay2022] as a "
        "reduction on the fitted rate of the same cast as received, and what a uniform layer "
        "of the measured depth must do to explain each. The deeper layer is from 3000 hours "
        "at 600 °C, the shallow one from 8000 hours at 550 °C.",
        "tbl:published",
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
                "Graded, strength as hardness": span([s["reduction"] for s in shapes]),
                "Power of hardness needed": span([p for s in shapes for p in s["power_needed"]], 2),
                "Uniform layer: strength ratio needed": span(
                    row["uniform_strength_ratio_needed"], 2
                ),
            }
        )
    names = ("High Mn, 600 °C", "High Mn, 550 °C", "Low Mn, 600 °C")
    for row, name in zip(rows, names, strict=True):
        row["Cast and treatment"] = name
    return _table(
        rows,
        "Reduction of the minimum creep rate by pre-carburisation [@eatonmckay2022]: measured, "
        "and from a graded layer whose creep strength is proportional to its hardness. The "
        "treatments are 3000 hours at 600 °C and 8000 hours at 550 °C. Ranges in the graded "
        "columns are over three assumed profile shapes and, for the power, over the tests. The "
        "last column is the uniform layer of @sec:tests. The Low Mn row rests on one "
        "as-received test and a borrowed exponent.",
        "tbl:graded",
    )


def averages(results: dict):
    def span(values, digits: int = 3) -> str:
        low, high = sig(min(values), digits), sig(max(values), digits)
        return low if low == high else f"{low} to {high}"

    def whole(values) -> str:
        low, high = (f"{float(sig(v, 2)):.0f}" for v in (min(values), max(values)))
        return low if low == high else f"{low} to {high}"

    names = ("High Mn, 600 °C", "High Mn, 550 °C", "Low Mn, 600 °C")
    rows = []
    for name, row in zip(names, results["uniform_or_graded"]["rows"], strict=True):
        shapes = list(row["by_shape"].values())
        rows.append(
            {
                "Cast and treatment": name,
                "Rate ratio: equivalent": whole(
                    [s["creep_rate_ratio"]["mean_strength"] for s in shapes]
                ),
                "mean coefficient": whole(
                    [s["creep_rate_ratio"]["mean_coefficient"] for s in shapes]
                ),
                "mean reduction": whole([s["creep_rate_ratio"]["mean_reduction"] for s in shapes]),
                "Reduction: graded": span([s["reduction"]["mean_strength"] for s in shapes]),
                "mean coefficient ": span([s["reduction"]["mean_coefficient"] for s in shapes]),
                "mean reduction ": span([s["reduction"]["mean_reduction"] for s in shapes]),
                "Surface / uniform stress": span(
                    [s["surface_stress_over_uniform"] for s in shapes]
                ),
            }
        )
    return _table(
        rows,
        "One graded layer replaced by a uniform layer of the published depth in three ways, "
        "with creep strength proportional to hardness: the equivalent layer (mean strength), "
        "the layer with the mean creep coefficient and the layer with the mean rate reduction. "
        "Rate ratio: creep rate of the bulk over that of the layer at one stress. Reduction: "
        "of the specimen's minimum creep rate; the equivalent layer gives the graded value. "
        "Ranges are over three assumed profile shapes. Treatments as in @tbl:graded.",
        "tbl:averages",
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
