"""Creep damage through a carburised layer: the numerical study. It writes results.json next
to this file.

    uv run python ../papers/layer-damage/study.py           # rewrite results.json
    uv run python ../papers/layer-damage/study.py --check   # compare with the stored

The data are the interrupted and sectioned creep tests at 550 °C on pre-carburised Type 316H
steel in `two_material_creep.precarburised_tests`. In the bars-in-parallel model every slice
of the section has the creep strain of the specimen, to within a fixed allowance (statements
D1 and D2). The depth to which a specimen has cracked at a given creep strain is then read
as the depth at which the creep ductility equals that strain: an *effective* ductility,
because a crack that has started at the surface concentrates stress ahead of itself, which
the model leaves out.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path

import numpy as np
from creep_numerics import type_316h
from scipy.stats import spearmanr

from two_material_creep import (
    HardnessProfile,
    harden_under_load,
    norton_steady,
    round_bar_parts,
    round_bar_slices,
    uniform_layer,
)
from two_material_creep import carburised_316h as earlier
from two_material_creep import precarburised_tests as tests
from two_material_creep.graded import SHAPES

HERE = Path(__file__).resolve().parent
SLICES = 400
SAME_STRAIN = 0.03  # % creep strain: tests this close were interrupted at the same target


def as_received_fit() -> tuple[float, float]:
    """Norton fit to the published rates of the High Mn cast as received: the exponent and
    the coefficient per hour."""
    stress, rate = np.array(tests.AS_RECEIVED).T
    exponent, intercept = np.polyfit(np.log(stress), np.log(rate), 1)
    return float(exponent), math.exp(float(intercept)) * 3600.0


N, BULK_COEFFICIENT = as_received_fit()
SMDE = type_316h.cast_bq_stress_modified_ductility(550)  # published for another cast of 316H


def _line(x: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    slope, intercept = np.polyfit(x, y, 1)
    return float(slope), float(intercept)


def cracking_against_strain() -> dict:
    """Depth of cracking against creep strain, test by test, and what it says if the cracked
    depth is where the ductility equals the creep strain."""
    rows = []
    for condition in tests.SECTIONED:
        strain = np.array([t.creep_strain for t in condition.tests])
        depth = np.array([t.mean_crack for t in condition.tests])
        hours = np.array([t.hours for t in condition.tests])
        slope, intercept = _line(depth, strain)
        same_strain = []
        for a, b in itertools.combinations(condition.tests, 2):
            if abs(a.creep_strain - b.creep_strain) <= SAME_STRAIN:
                fast, slow = sorted((a, b), key=lambda t: t.hours)
                same_strain.append(
                    {
                        "creep_strain": 0.5 * (a.creep_strain + b.creep_strain),
                        "stresses": [fast.stress, slow.stress],
                        "hours": [fast.hours, slow.hours],
                        "rate_ratio": (fast.creep_strain / fast.hours)
                        / (slow.creep_strain / slow.hours),
                        "depth_ratio": slow.mean_crack / fast.mean_crack,
                    }
                )
        rows.append(
            {
                "condition": condition.name,
                "carburised_depth": condition.carburised_depth,
                "tests": [
                    {
                        "stress": t.stress,
                        "creep_strain": t.creep_strain,
                        "loading_plastic_strain": t.loading_plastic_strain,
                        "hours": t.hours,
                        "mean_crack": t.mean_crack,
                        "crack_scatter": t.crack_scatter,
                        "deepest_crack": t.deepest_crack,
                        "mean_crack_over_depth": t.mean_crack / condition.carburised_depth,
                    }
                    for t in condition.tests
                ],
                # creep strain (%) = intercept + slope * mean crack depth (mm)
                "strain_per_depth": slope,
                "strain_at_surface": intercept,
                "strain_at_carburised_depth": intercept + slope * condition.carburised_depth,
                "rank_correlation_with_strain": float(spearmanr(depth, strain)[0]),
                "rank_correlation_with_hours": float(spearmanr(depth, hours)[0]),
                "rank_correlation_with_loading_strain": float(
                    spearmanr(depth, [t.loading_plastic_strain for t in condition.tests])[0]
                ),
                "same_strain_pairs": same_strain,
            }
        )
    pairs = [pair for row in rows for pair in row["same_strain_pairs"]]
    return {
        "rows": rows,
        "largest_rate_ratio": max(pair["rate_ratio"] for pair in pairs),
        "depth_ratios": sorted(pair["depth_ratio"] for pair in pairs),
        "smallest_strain_with_cracks": min(
            t.creep_strain for c in tests.SECTIONED for t in c.tests
        ),
    }


def _profile(condition: tests.Sectioned, shape: str) -> HardnessProfile:
    return HardnessProfile(
        condition.hardness_ratio, condition.carburised_depth, shape, tests.DEPTH_THRESHOLD
    )


def stress_modified_ductility() -> dict:
    """The published stress-modified ductility of another cast, evaluated at the local stress
    of the layer with nothing fitted: creep strength proportional to hardness, three assumed
    profile shapes, and the average creep rate of each test."""
    by_shape = {}
    for shape in SHAPES:
        ratios, rates, exponents = [], [], {}
        for condition in tests.SECTIONED:
            profile = _profile(condition, shape)
            shares, strengths = round_bar_slices(tests.SPECIMEN_DIAMETER, profile, SLICES)
            mean_strength = float(shares @ strengths)
            local, strain = [], []
            for test in condition.tests:
                rate = test.creep_strain / 100.0 / test.hours
                strength = float(profile.ratio(test.mean_crack))
                stress = test.stress / mean_strength * strength
                predicted = (
                    SMDE.coefficient * rate**SMDE.rate_exponent * stress ** (-SMDE.stress_exponent)
                )
                ratios.append(test.creep_strain / 100.0 / predicted)
                rates.append(rate)
                local.append(strength)
                strain.append(test.creep_strain)
            # the exponent m in strain ~ strength^(-m) at the depth of cracking
            exponents[condition.name] = -_line(np.log(local), np.log(strain))[0]
        logs = np.log(ratios)
        by_shape[shape] = {
            "observed_over_predicted_median": float(np.exp(np.median(logs))),
            "observed_over_predicted_range": [float(min(ratios)), float(max(ratios))],
            "scatter_factor": float(np.exp(logs.std())),
            # slope of log(observed / predicted) against log(average creep rate)
            "trend_with_rate": _line(np.log(rates), logs)[0],
            "stress_exponent_from_cracking": exponents,
        }
    return {
        "rate_exponent": SMDE.rate_exponent,
        "stress_exponent": SMDE.stress_exponent,
        "by_shape": by_shape,
    }


def uniform_layer_damage() -> dict:
    """What a uniform layer with the mean strength understates at the surface, if the creep
    strength follows the hardness and the ductility falls with stress (statement D5)."""
    rows = []
    for condition in tests.SECTIONED:
        peak_over_mean = []
        for shape in SHAPES:
            (shares, strengths), _ = round_bar_parts(
                tests.SPECIMEN_DIAMETER, _profile(condition, shape), SLICES
            )
            peak_over_mean.append(uniform_layer(shares, strengths, N).peak_over_mean)
        rows.append(
            {
                "condition": condition.name,
                "surface_over_mean_strength": peak_over_mean,
                "damage_rate_factor": [r**SMDE.stress_exponent for r in peak_over_mean],
            }
        )
    return {"stress_exponent": SMDE.stress_exponent, "rows": rows}


def carburised_in_service() -> dict:
    """A layer that hardens while the section is under load, against a specimen carburised
    first and loaded after. Loaded while alike, the layer starts at the mean stress and gains
    stress as it hardens, so by statement D1 its creep strain is below the specimen's."""
    share = tests.layer_share(tests.CONDITIONS[0].carburised_depth)
    shares = np.array([1.0 - share, share])
    moduli = np.full(2, tests.MODULUS_AS_RECEIVED)
    rows = []
    for load, strength in itertools.product((100.0, 240.0), (1.75, 2.0, 2.27)):
        final = BULK_COEFFICIENT * np.array([1.0, strength**-N])
        steady = norton_steady(load, shares, final, N)
        bound = (steady[1] - load) / moduli[1]
        steady_rate = float(final[0] * steady[0] ** N)
        lags = {}
        for label, strains in (("at_once", 0.0), ("over_0.1_%", 1e-3), ("over_1_%", 1e-2)):
            hardening_hours = strains / steady_rate  # the specimen creeps about this far in it

            def coefficients(hours: float, span=hardening_hours, target=strength) -> np.ndarray:
                done = 1.0 if span == 0.0 else min(hours / span, 1.0)
                return BULK_COEFFICIENT * np.array([1.0, (1.0 + (target - 1.0) * done) ** -N])

            history = harden_under_load(
                load, shares, moduli, N, coefficients, hardening_hours + 0.03 / steady_rate
            )
            gained = history.total_strain - history.total_strain[0]
            lag = gained - history.creep_strain[1]
            lags[label] = {"largest": float(lag.max()), "least": float(lag.min())}
        rows.append(
            {
                "load": load,
                "strength_ratio": strength,
                "layer_steady_stress": float(steady[1]),
                "lag_bound": float(bound),
                "lag": lags,
            }
        )
    return {"layer_share": share, "rows": rows}


def run() -> dict:
    return {
        "cracking_against_strain": cracking_against_strain(),
        "stress_modified_ductility": stress_modified_ductility(),
        "uniform_layer_damage": uniform_layer_damage(),
        "carburised_in_service": carburised_in_service(),
        "earlier_values": {
            "layer_ductility": earlier.LAYER_DUCTILITY,
            "ductility_reduction": earlier.DUCTILITY_REDUCTION,
        },
        "creep_exponent": N,
        "modulus": tests.MODULUS_AS_RECEIVED,
        "tests": sum(len(condition.tests) for condition in tests.SECTIONED),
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
