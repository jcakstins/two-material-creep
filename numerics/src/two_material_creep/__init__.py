"""Numerical models of creep in structures made of two materials. They put numbers on the
machine-checked statements in `lean/TwoMaterialCreep` and test the cases those do not cover.
Materials, creep laws, ductility and the single-point dwell come from `creep_numerics`.

    two_bar          two bars sharing one strain under a fixed load: solver and closed forms
    carburised_316h  values for 316H with a carburised layer, each with its source

Units: stress in MPa, time in hours, strain as a fraction, temperature in °C, length in mm.
"""

from .two_bar import (
    Bar,
    RambergOsgood,
    TwoBar,
    TwoBarHistory,
    loading_mismatch,
    matching_modulus_ratio,
    norton_steady_stresses,
    strain_per_time_constant,
    thin_layer_clock,
)

__all__ = [
    "Bar",
    "RambergOsgood",
    "TwoBar",
    "TwoBarHistory",
    "loading_mismatch",
    "matching_modulus_ratio",
    "norton_steady_stresses",
    "strain_per_time_constant",
    "thin_layer_clock",
]
