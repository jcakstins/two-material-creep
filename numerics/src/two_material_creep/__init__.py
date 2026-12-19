"""Numerical models of creep in structures made of two materials. They put numbers on the
machine-checked statements in `lean/TwoMaterialCreep` and test the cases those do not cover.
Materials, creep laws, ductility and the single-point dwell come from `creep_numerics`.

    two_bar          two bars sharing one strain under a fixed load: solver and closed forms
    bars             any number of bars sharing one strain: solver and closed forms
    graded           a layer whose hardness falls with depth, cut into slices
    damage           creep damage in each bar, and a layer that hardens under load
    precarburised_tests  published creep tests on pre-carburised steel
    carburised_316h  an earlier set of values for 316H with a carburised layer, with sources

Units: stress in MPa, time in hours, strain as a fraction, temperature in °C, length in mm.
"""

from .bars import Bars, BarsHistory, load_together, norton_steady, over_strains, proof_stress
from .damage import (
    creep_strain_from_measured,
    harden_under_load,
    smde_ductility,
    smde_steady_damage_rates,
    strain_damage,
)
from .graded import (
    HardnessProfile,
    UniformLayer,
    power_needed,
    rate_reduction,
    round_bar_parts,
    round_bar_slices,
    uniform_layer,
)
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
    "Bars",
    "BarsHistory",
    "HardnessProfile",
    "RambergOsgood",
    "TwoBar",
    "TwoBarHistory",
    "UniformLayer",
    "creep_strain_from_measured",
    "harden_under_load",
    "load_together",
    "loading_mismatch",
    "matching_modulus_ratio",
    "norton_steady",
    "norton_steady_stresses",
    "over_strains",
    "power_needed",
    "proof_stress",
    "rate_reduction",
    "round_bar_parts",
    "round_bar_slices",
    "smde_ductility",
    "smde_steady_damage_rates",
    "strain_damage",
    "strain_per_time_constant",
    "thin_layer_clock",
    "uniform_layer",
]
