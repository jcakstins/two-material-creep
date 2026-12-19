"""The numerical study of the two-bar paper. It writes results.json next to this file; the
paper is typeset from that file and from nothing else.

    uv run python ../papers/two-bar-redistribution/study.py           # rewrite results.json
    uv run python ../papers/two-bar-redistribution/study.py --check   # compare with the stored

Every case is the carburised Type 316H steel of `two_material_creep.carburised_316h`: bar 1
is the bulk and bar 2 the carburised layer, both at 550 °C.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path

import numpy as np
from creep_numerics import CreepLaw, Ductility, Material, simulate_dwell

from two_material_creep import (
    Bar,
    TwoBar,
    loading_mismatch,
    matching_modulus_ratio,
    norton_steady_stresses,
    strain_per_time_constant,
)
from two_material_creep import carburised_316h as steel
from two_material_creep import precarburised_tests as tests

HERE = Path(__file__).resolve().parent
N = steel.CREEP_EXPONENT
LOADS = (140.0, 200.0, 260.0)  # mean stress in MPa: the range of the thesis's tests and models
LAYER_SHARES = (0.025, 0.1, 0.57)  # thin plant-like layers and the thesis's hollow specimen
TIME_CONSTANTS = 40.0  # each case is run for this many time constants of the approach


def coefficients(reduction: float = steel.CREEP_RATE_REDUCTION) -> tuple[float, float]:
    return (steel.BULK_CREEP_COEFFICIENT, steel.BULK_CREEP_COEFFICIENT / reduction)


def carburised(layer_share: float, **layer_options: float) -> TwoBar:
    return TwoBar(
        Bar(steel.bulk(), 1.0 - layer_share), Bar(steel.layer(**layer_options), layer_share)
    )


def specimen() -> dict:
    """The hollow specimen of the thesis against the steady-state formula. The layer's creep
    coefficient was fitted to this test with that formula, so this checks the arithmetic."""
    shares = (1.0 - steel.SPECIMEN_LAYER_SHARE, steel.SPECIMEN_LAYER_SHARE)
    steady = norton_steady_stresses(steel.SPECIMEN_STRESS, shares, coefficients(), N)
    return {
        "layer_share": steel.SPECIMEN_LAYER_SHARE,
        "stress": steel.SPECIMEN_STRESS,
        "steady_stresses": steady,
        "rate_reduction_model": (steel.SPECIMEN_STRESS / steady[0]) ** N,
        "rate_reduction_measured": steel.SPECIMEN_RATE_REDUCTION,
    }


def matching() -> dict:
    """Elastic loading: the ratio of moduli against the ratio that leaves nothing to
    redistribute, over the ranges of the two layer properties."""
    reductions = (
        steel.CREEP_RATE_REDUCTION_RANGE[0],
        steel.CREEP_RATE_REDUCTION,
        steel.CREEP_RATE_REDUCTION_RANGE[1],
    )
    moduli = (steel.LAYER_MODULUS_RANGE[0], steel.LAYER_MODULUS, steel.LAYER_MODULUS_RANGE[1])
    share, load = 0.1, 200.0
    rows = []
    for modulus in moduli:
        for reduction in reductions:
            structure = carburised(share, modulus=modulus, creep_rate_reduction=reduction)
            start = structure.stresses(load, (0.0, 0.0))
            steady = norton_steady_stresses(load, (1.0 - share, share), coefficients(reduction), N)
            rows.append(
                {
                    "layer_modulus": modulus,
                    "creep_rate_reduction": reduction,
                    "modulus_ratio": modulus / steel.BULK_MODULUS,
                    "matching_ratio": matching_modulus_ratio(coefficients(reduction), N),
                    "start_over_steady_layer": start[1] / steady[1],
                    "start_over_steady_bulk": start[0] / steady[0],
                }
            )
    return {"layer_share": share, "load": load, "rows": rows}


def _case(load: float, share: float, plastic: bool) -> dict:
    shares = (1.0 - share, share)
    structure = carburised(share)
    curves = (steel.BULK_TENSILE, steel.LAYER_TENSILE)
    mismatch = loading_mismatch(load, shares, curves) if plastic else 0.0
    start = structure.stresses(load, (0.0, 0.0), mismatch)
    steady = norton_steady_stresses(load, shares, coefficients(), N)
    steady_rate = steel.BULK_CREEP_COEFFICIENT * steady[0] ** N
    per_constant = strain_per_time_constant(
        load, shares, (steel.BULK_MODULUS, steel.LAYER_MODULUS), coefficients(), N
    )
    time_constant = per_constant / steady_rate
    hours = TIME_CONSTANTS * time_constant
    history = structure.simulate(load, hours, mismatch)
    line = steady_rate * history.hours
    sheds = 1 if start[1] >= steady[1] else 0  # the bar that starts above its steady stress
    modulus = structure.bars[sheds].material.modulus
    allowance = structure.follow_up(sheds) / modulus * (start[sheds] - steady[sheds])
    excess = history.creep_strain - line  # creep strain beyond the steady-state line
    # The rate of the common total strain is the stiffness-weighted mean of the two creep
    # rates (differentiate the reduction). Its lowest value is what a test would report as
    # the minimum creep rate.
    weight = structure.follow_up() - 1.0  # share[1]*E[1] / (share[0]*E[0])
    weight = weight / (1.0 + weight)
    a_bulk, a_layer = coefficients()
    total_rate = (1.0 - weight) * a_bulk * history.stress[0] ** N + weight * a_layer * (
        history.stress[1] ** N
    )
    # The proved bounds, at every sampled instant (statements S1, S2)
    slack = 1e-12
    assert np.all(np.diff(history.stress[sheds]) <= 1e-6)
    assert np.all(excess[sheds] >= -slack) and np.all(excess[sheds] <= allowance + slack)
    assert np.all(excess[1 - sheds] <= slack) and np.all(excess[1 - sheds] >= -allowance - slack)
    # When each bar would reach its ductility: steady-state estimate and the two-bar model
    life = []
    for bar, ductility in enumerate((steel.BULK_DUCTILITY, steel.LAYER_DUCTILITY)):
        steady_life = ductility / steady_rate
        long_run = structure.simulate(load, 1.5 * steady_life, mismatch)
        reached = np.interp(ductility, long_run.creep_strain[bar], long_run.hours)
        life.append({"steady_estimate": steady_life, "two_bar": float(reached)})
    row = {
        "load": load,
        "layer_share": share,
        "loading": "plastic" if plastic else "elastic",
        "mismatch": mismatch,
        "loading_strain": start[0] / steel.BULK_MODULUS
        + (steel.BULK_TENSILE.plastic_strain(start[0]) if plastic else 0.0),
        "start_stresses": start,
        "steady_stresses": steady,
        "steady_rate": steady_rate,
        "time_constant": time_constant,
        "strain_per_time_constant": per_constant,
        "shedding_bar": sheds,
        "allowance": allowance,
        "layer_excess_strain": float(excess[1, -1]),
        "bulk_excess_strain": float(excess[0, -1]),
        "lowest_strain_rate_over_steady": float(total_rate.min() / steady_rate),
        "end_stresses": [float(history.stress[0, -1]), float(history.stress[1, -1])],
        "life": life,
    }
    return row


def cases() -> dict:
    rows = [
        _case(load, share, plastic)
        for plastic in (False, True)
        for load in LOADS
        for share in LAYER_SHARES
    ]
    return {"time_constants_run": TIME_CONSTANTS, "rows": rows}


def history_for_figure() -> dict:
    """One case in full for the figure: a 10 % layer loaded plastically to 200 MPa, with the
    single-point upper bound of statement S3 alongside."""
    load, share = 200.0, 0.1
    shares = (1.0 - share, share)
    structure = carburised(share)
    mismatch = loading_mismatch(load, shares, (steel.BULK_TENSILE, steel.LAYER_TENSILE))
    steady = norton_steady_stresses(load, shares, coefficients(), N)
    steady_rate = steel.BULK_CREEP_COEFFICIENT * steady[0] ** N
    per_constant = strain_per_time_constant(
        load, shares, (steel.BULK_MODULUS, steel.LAYER_MODULUS), coefficients(), N
    )
    hours = TIME_CONSTANTS * per_constant / steady_rate
    history = structure.simulate(load, hours, mismatch)
    single = simulate_dwell(
        steel.layer(),
        start_stress=float(history.stress[1, 0]),
        hours=hours,
        follow_up=structure.follow_up(),
        primary_stress=steady[1],
    )
    assert np.all(history.stress[1] <= single.stress + 1e-9)  # statement S3
    allowance = structure.follow_up() / steel.LAYER_MODULUS * (history.stress[1, 0] - steady[1])
    return {
        "load": load,
        "layer_share": share,
        "steady_stresses": steady,
        "steady_rate": steady_rate,
        "time_constant": per_constant / steady_rate,
        "allowance": allowance,
        "hours": history.hours.tolist(),
        "stress": history.stress.tolist(),
        "creep_strain": history.creep_strain.tolist(),
        "single_point_stress": single.stress.tolist(),
        "single_point_creep_strain": single.creep_strain.tolist(),
        "largest_gap_to_single_point": float(np.max(single.stress - history.stress[1])),
    }


def displacement_control() -> dict:
    """No load: the stresses come from a mismatch strain alone (statements N4, N5). The damage
    of the layer against how fast its partner creeps, with a rate-dependent ductility."""
    rate_exponent = 0.28
    ductility = Ductility(coefficient=0.5, rate_exponent=rate_exponent)
    a_bulk, a_layer = coefficients()
    shares, hours, mismatch = (0.5, 0.5), 1e4, -1.5e-3
    layer = Material(steel.LAYER_MODULUS, CreepLaw.norton(a_layer, N), ductility)
    rows = []
    for partner_factor in (0.0, 1.0, 10.0, 100.0, 1000.0):
        creep = CreepLaw.norton(a_bulk * partner_factor, N) if partner_factor else CreepLaw(())
        structure = TwoBar(
            Bar(Material(steel.BULK_MODULUS, creep, ductility), shares[0]), Bar(layer, shares[1])
        )
        history = structure.simulate(0.0, hours, mismatch)
        effective = a_layer + a_bulk * partner_factor * (shares[1] / shares[0]) ** N
        single = simulate_dwell(
            Material(steel.LAYER_MODULUS, CreepLaw.norton(effective, N), ductility),
            start_stress=float(history.stress[1, 0]),
            hours=hours,
            follow_up=structure.follow_up(),
        )
        closed = (a_layer / effective) ** (1.0 - rate_exponent) * single.total_damage
        rows.append(
            {
                "partner_creep_factor": partner_factor,
                "start_stress": float(history.stress[1, 0]),
                "end_stress": float(history.stress[1, -1]),
                "layer_damage": float(history.damage[1, -1]),
                "closed_form_damage": closed,
                "layer_creep_strain": float(history.creep_strain[1, -1]),
            }
        )
    damages = [row["layer_damage"] for row in rows]
    assert all(later < earlier for earlier, later in itertools.pairwise(damages))
    return {"hours": hours, "mismatch": mismatch, "rate_exponent": rate_exponent, "rows": rows}


def published_tests() -> dict:
    """The published minimum creep rates of pre-carburised specimens against what shedding
    load to the layer can explain. The exponent and coefficient of the bulk are fitted to the
    published rates of the same cast as received; nothing else is fitted."""
    stress, rate = np.array(tests.AS_RECEIVED).T
    exponent, intercept = np.polyfit(np.log(stress), np.log(rate), 1)
    scatter = np.exp(np.log(rate) - (intercept + exponent * np.log(stress)))

    def as_received(at: float) -> float:
        return math.exp(intercept) * at**exponent

    rows = []
    for condition in tests.CONDITIONS:
        share = tests.layer_share(condition.carburised_depth)
        shares = (1.0 - share, share)
        ratio = steel.CREEP_RATE_REDUCTION ** (1.0 / exponent)  # layer over bulk stress, steady
        predicted = (shares[0] + shares[1] * ratio) ** exponent
        for load, measured in condition.tests:
            reduction = as_received(load) / measured
            bulk_needed = load / reduction ** (1.0 / exponent)
            layer_needed = (load - shares[0] * bulk_needed) / shares[1]
            at_proof = (load - shares[1] * tests.PROOF_STRESS_LAYER) / shares[0]
            # the creep-rate ratio that the steady state would need to give this reduction
            ratio_needed = (reduction ** (1.0 / exponent) - shares[0]) / shares[1]
            # the layer share, and so the depth, that the steady state would need instead
            share_needed = (reduction ** (1.0 / exponent) - 1.0) / (ratio - 1.0)
            depth_needed = 0.5 * tests.SPECIMEN_DIAMETER * (1.0 - math.sqrt(1.0 - share_needed))
            rows.append(
                {
                    "condition": condition.name,
                    "carburised_depth": condition.carburised_depth,
                    "layer_share": share,
                    "stress": load,
                    "measured_rate_per_second": measured,
                    "as_received_rate_per_second": as_received(load),
                    "measured_reduction": reduction,
                    "two_bar_reduction": predicted,
                    "layer_stress_needed": layer_needed,
                    "reduction_with_layer_at_proof": (load / at_proof) ** exponent,
                    "creep_rate_ratio_needed": ratio_needed**exponent,
                    "carburised_depth_needed": depth_needed,
                }
            )
    return {
        "fitted_exponent": float(exponent),
        "fitted_coefficient_per_second": float(math.exp(intercept)),
        "as_received_scatter": [float(scatter.min()), float(scatter.max())],
        "layer_proof_stress": tests.PROOF_STRESS_LAYER,
        "creep_rate_reduction_used": steel.CREEP_RATE_REDUCTION,
        "rows": rows,
    }


def run() -> dict:
    return {
        "published_tests": published_tests(),
        "specimen": specimen(),
        "matching": matching(),
        "cases": cases(),
        "history": history_for_figure(),
        "displacement_control": displacement_control(),
    }


def _differences(stored, fresh, path: str = "") -> list[str]:
    if isinstance(stored, dict) and isinstance(fresh, dict):
        if stored.keys() != fresh.keys():
            return [f"{path}: keys differ"]
        return [d for key in stored for d in _differences(stored[key], fresh[key], f"{path}/{key}")]
    if isinstance(stored, list) and isinstance(fresh, list):
        if len(stored) != len(fresh):
            return [f"{path}: lengths differ"]
        pairs = zip(stored, fresh, strict=True)
        return [d for i, (a, b) in enumerate(pairs) for d in _differences(a, b, f"{path}[{i}]")]
    if isinstance(stored, float) or isinstance(fresh, float):
        close = math.isclose(stored, fresh, rel_tol=1e-6, abs_tol=1e-12)
        return [] if close else [f"{path}: {stored} stored, {fresh} now"]
    return [] if stored == fresh else [f"{path}: {stored!r} stored, {fresh!r} now"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="compare with the stored results")
    options = parser.parse_args()
    fresh = json.loads(json.dumps(run()))
    target = HERE / "results.json"
    if options.check:
        problems = _differences(json.loads(target.read_text(encoding="utf-8")), fresh)
        if problems:
            raise SystemExit("results.json differs from a fresh run:\n" + "\n".join(problems[:20]))
        print("results.json matches a fresh run")
    else:
        target.write_text(json.dumps(fresh, indent=1) + "\n", encoding="utf-8")
        print(f"wrote {target}")
