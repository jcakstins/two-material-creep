"""Published creep tests on pre-carburised Type 316H steel at 550 °C.

Source: C. Eaton-Mckay, K. Yan, M. D. Callaghan and E. Jimenez-Melero, "Creep performance of
carburized 316H stainless steel at 550 °C", Journal of Nuclear Materials 558 (2022) 153329,
doi:10.1016/j.jnucmat.2021.153329, read in the authors' accepted manuscript. The values below
are its "High Mn" cast: minimum creep rates from its Table 4 (which also collects rates from
three earlier studies of the same cast), depths from its Table 2. Specimens were solid
cylinders of 7 mm diameter, tested in air.

The paper reports that specimens loaded to 318 MPa and above cracked in the carburised layer
on loading; those tests are left out here.
"""

from __future__ import annotations

from typing import NamedTuple

_PER_SECOND = 3600.0  # multiply a rate per second by this to get a rate per hour

SPECIMEN_DIAMETER = 7.0  # mm

# (stress in MPa, minimum creep rate per second), material as received from service
AS_RECEIVED = (
    (230.0, 1.4e-10),
    (240.0, 1.3e-10),
    (240.0, 1.6e-10),
    (260.0, 5.4e-10),
    (270.0, 6.9e-10),
    (280.0, 8.1e-10),
    (280.0, 6.2e-10),
    (300.0, 1.4e-9),
    (320.0, 3.7e-9),
    (320.0, 2.3e-9),
    (320.0, 2.7e-9),
    (320.0, 3.8e-9),
)


class Condition(NamedTuple):
    """One pre-conditioning treatment in simulated reactor gas, and the tests after it."""

    name: str
    carburised_depth: float  # mm, the paper's "carburized depth"
    oxide_thickness: float  # mm
    tests: tuple[tuple[float, float], ...]  # (stress in MPa, minimum creep rate per second)


CONDITIONS = (
    Condition(
        "3000 h at 600 °C",
        0.138,
        0.110,
        ((200.0, 1.7e-11), (220.0, 4.2e-11), (240.0, 8.2e-11), (275.0, 2.7e-10), (296.0, 6.9e-10)),
    ),
    Condition("8000 h at 550 °C", 0.034, 0.053, ((240.0, 6.3e-11),)),
)

# 0.2 % proof stress in MPa at 550 °C: the cast as received (the paper's Table 2), and the
# carburised layer alone, which the paper quotes from tests on hollowed specimens.
PROOF_STRESS_AS_RECEIVED = 189.0
PROOF_STRESS_LAYER = 516.0


def layer_share(depth: float, diameter: float = SPECIMEN_DIAMETER) -> float:
    """Share of a solid round section taken by a surface layer of the given depth."""
    return 1.0 - (1.0 - 2.0 * depth / diameter) ** 2


def per_hour(rate_per_second: float) -> float:
    return rate_per_second * _PER_SECOND
