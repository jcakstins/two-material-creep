"""Numbers that more than one section quotes, each worked out once from the stored results."""

from __future__ import annotations

from dataclasses import dataclass

from context import Context
from wording import sig

RATE_FREE = "ductility does not depend on rate"  # the constants used where one set is needed


def signed(value: float, digits: int = 2) -> str:
    """`value` to `digits` significant figures with a true minus sign."""
    return sig(value, digits).replace("-", "\u2212")


def span(values, digits: int = 2) -> str:
    """The range of `values` in words: "1.4 to 2.3"."""
    low, high = signed(min(values), digits), signed(max(values), digits)
    return low if low == high else f"{low} to {high}"


@dataclass(frozen=True)
class Facts:
    wall: float  # mm
    radius_ratios: list[float]
    surface_factor: dict[str, float]  # Spindler's factor at a free surface, by constants
    constants: dict[str, list[float]]
    shapes: list[dict]  # every tube, layer and profile shape: one row of steady-state numbers
    plain: list[dict]  # every tube and layer, the numbers that do not depend on the shape
    layered_runs: list[dict]  # solver runs with a layer
    plain_runs: list[dict]  # solver runs without one
    hoop_strain: dict[str, list[float]]  # % at which cracking reaches the carburised depth
    uniaxial_strain: list[float]  # % creep strain for the same in the uniaxial tests
    reference_stress: float

    def over(self, key: str) -> list[float]:
        return [row[key] for row in self.shapes]

    def lags(self) -> list[float]:
        """% strain by which the surface layer ends behind what the diameter records."""
        return [100 * case["surface_lag_end"] for run in self.layered_runs for case in run]

    def lag_over_elastic(self) -> list[float]:
        return [
            case["surface_lag_end"] / case["elastic_scale"]
            for run in self.layered_runs + self.plain_runs
            for case in run
        ]


def facts(paper: Context) -> Facts:
    results = paper.results
    steady = results["steady_state"]
    runs = results["before_the_steady_state"]["rows"]
    cracking = results["cracking_in_a_tube"]["rows"]
    return Facts(
        wall=results["wall"],
        radius_ratios=sorted({row["radius_ratio"] for row in steady["rows"]}),
        surface_factor=steady["surface_factor"],
        constants=steady["spindler"],
        shapes=[shape for row in steady["rows"] for shape in row["by_shape"].values()],
        plain=steady["rows"],
        layered_runs=[list(r["cases"].values()) for r in runs if r["strength_ratio"] > 1.0],
        plain_runs=[list(r["cases"].values()) for r in runs if r["strength_ratio"] == 1.0],
        hoop_strain={
            name: [row["hoop_strain"][name] for row in cracking] for name in steady["spindler"]
        },
        uniaxial_strain=[row["uniaxial_strain"] for row in cracking],
        reference_stress=results["before_the_steady_state"]["reference_stress"],
    )
