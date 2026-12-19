"""The many-bar solver and the graded layer against the closed forms and the proved bounds."""

import numpy as np
import pytest
from creep_numerics import CreepLaw, Ductility, Material

from two_material_creep import (
    Bar,
    Bars,
    HardnessProfile,
    RambergOsgood,
    TwoBar,
    load_together,
    loading_mismatch,
    norton_steady,
    norton_steady_stresses,
    over_strains,
    power_needed,
    proof_stress,
    rate_reduction,
    round_bar_slices,
)
from two_material_creep import carburised_316h as steel
from two_material_creep.graded import SHAPES

N = steel.CREEP_EXPONENT
SHARES = (0.5, 0.2, 0.2, 0.1)
MODULI = (157e3, 170e3, 190e3, 205e3)
SLOWER = (1.0, 3.0, 40.0, 500.0)  # each bar creeps this many times more slowly than the first


def four_bars() -> Bars:
    ductility = Ductility.constant(0.05)
    return Bars(
        tuple(
            Bar(
                Material(
                    modulus, CreepLaw.norton(steel.BULK_CREEP_COEFFICIENT / slower, N), ductility
                ),
                share,
            )
            for share, modulus, slower in zip(SHARES, MODULI, SLOWER, strict=True)
        )
    )


def coefficients() -> np.ndarray:
    return steel.BULK_CREEP_COEFFICIENT / np.array(SLOWER)


def test_two_of_many_bars_are_the_two_bar_model() -> None:
    pair = TwoBar(Bar(steel.bulk(), 0.9), Bar(steel.layer(), 0.1))
    many = Bars(pair.bars)
    two = pair.simulate(200.0, 1e4, mismatch=4e-4)
    several = many.simulate(200.0, 1e4, mismatch=(0.0, 4e-4))
    assert several.stress == pytest.approx(two.stress, rel=1e-8)
    assert several.creep_strain == pytest.approx(two.creep_strain, rel=1e-6, abs=1e-12)


def test_stresses_carry_the_load_and_share_one_strain() -> None:
    structure, creep, mismatch = four_bars(), (1e-4, 3e-4, 0.0, 2e-4), (0.0, 1e-4, 5e-4, 9e-4)
    stress = structure.stresses(230.0, creep, mismatch)
    assert structure.shares @ stress == pytest.approx(230.0)
    strain = stress / structure.moduli + np.array(creep) + np.array(mismatch)
    assert strain == pytest.approx(np.full(4, structure.total_strain(230.0, creep, mismatch)))


def test_norton_steady_state_is_steady_and_matches_two_bars() -> None:
    steady = norton_steady(230.0, SHARES, coefficients(), N)
    assert np.array(SHARES) @ steady == pytest.approx(230.0)
    rates = coefficients() * steady**N
    assert rates == pytest.approx(np.full(4, rates[0]), rel=1e-10)
    pair = norton_steady_stresses(200.0, (0.9, 0.1), coefficients()[:2], N)
    assert norton_steady(200.0, (0.9, 0.1), coefficients()[:2], N) == pytest.approx(pair)


@pytest.mark.parametrize("mismatch", [(0.0, 0.0, 0.0, 0.0), (0.0, 2e-4, 9e-4, 4e-4)])
def test_creep_strain_total_strain_and_stress_stay_within_the_spread(mismatch) -> None:
    """Statements M1, M2 and M3 at every stored instant, and the approach to the steady state."""
    structure, load = four_bars(), 230.0
    steady = norton_steady(load, SHARES, coefficients(), N)
    rate = float(coefficients()[0] * steady[0] ** N)
    start = structure.stresses(load, (0.0,) * 4, mismatch)
    over = over_strains(start, steady, structure.moduli)
    spread = over.max() - over.min()
    assert over.max() >= 0.0 >= over.min()
    history = structure.simulate(load, 400.0 * spread / rate, mismatch)
    line = rate * history.hours
    excess = history.creep_strain - line
    total = history.total_strain - history.total_strain[0] - line
    slack = 1e-12
    assert np.all(excess >= (over - over.max())[:, None] - slack)
    assert np.all(excess <= (over - over.min())[:, None] + slack)
    assert np.all(total >= -over.max() - slack) and np.all(total <= -over.min() + slack)
    band = structure.moduli[:, None] * spread
    assert np.all(np.abs(history.stress - steady[:, None]) <= band + 1e-6)
    assert history.stress[:, -1] == pytest.approx(steady, rel=1e-4)


def test_loading_together_matches_the_two_bar_mismatch() -> None:
    curves = (steel.BULK_TENSILE, steel.LAYER_TENSILE)
    strain, stress, plastic = load_together(240.0, (0.9, 0.1), curves)
    assert 0.9 * stress[0] + 0.1 * stress[1] == pytest.approx(240.0)
    assert stress / np.array([c.modulus for c in curves]) + plastic == pytest.approx(
        np.full(2, strain)
    )
    assert plastic[1] - plastic[0] == pytest.approx(loading_mismatch(240.0, (0.9, 0.1), curves))


def test_proof_stress_of_one_bar_is_that_of_its_curve() -> None:
    curve = RambergOsgood(150e3, 400.0, 8.0)
    assert proof_stress((1.0,), (curve,)) == pytest.approx(400.0 * 0.002 ** (1.0 / 8.0))


@pytest.mark.parametrize("shape", SHAPES)
def test_hardness_profile_passes_through_both_published_values(shape: str) -> None:
    profile = HardnessProfile(2.3, 0.14, shape)
    assert profile.ratio(0.0) == pytest.approx(2.3)
    assert profile.ratio(0.14) == pytest.approx(1.2)
    depths = np.linspace(0.0, 1.0, 200)
    assert np.all(np.diff(profile.ratio(depths)) <= 0.0)
    assert profile.ratio(profile.reach()) == pytest.approx(1.0, abs=2e-4)


@pytest.mark.parametrize("shape", SHAPES)
def test_slices_fill_the_section_and_converge(shape: str) -> None:
    profile = HardnessProfile(2.3, 0.14, shape)
    coarse = round_bar_slices(7.0, profile, 100)
    fine = round_bar_slices(7.0, profile, 800)
    assert coarse[0].sum() == pytest.approx(1.0) and fine[0].sum() == pytest.approx(1.0)
    assert coarse[1][-1] == 1.0
    assert rate_reduction(*coarse, 9.8) == pytest.approx(rate_reduction(*fine, 9.8), rel=1e-3)


def test_power_needed_inverts_the_rate_reduction() -> None:
    shares, ratios = round_bar_slices(7.0, HardnessProfile(2.3, 0.14), 200)
    assert rate_reduction(shares, ratios, 9.8, 0.0) == pytest.approx(1.0)
    reduction = rate_reduction(shares, ratios, 9.8, 1.7)
    assert power_needed(shares, ratios, 9.8, reduction) == pytest.approx(1.7)


def test_a_sliced_section_creeps_at_the_closed_form_rate() -> None:
    """The steady creep rate of a sliced round bar in the solver against statement M4."""
    exponent, coefficient = 9.8, 1e-27
    shares, ratios = round_bar_slices(7.0, HardnessProfile(2.3, 0.14), 6)
    ductility = Ductility.constant(0.05)
    structure = Bars(
        tuple(
            Bar(
                Material(150e3, CreepLaw.norton(coefficient * r**-exponent, exponent), ductility), s
            )
            for s, r in zip(shares, ratios, strict=True)
        )
    )
    alone = coefficient * 240.0**exponent
    history = structure.simulate(240.0, 5e-3 / alone)
    rate = (history.total_strain[-1] - history.total_strain[-2]) / (
        history.hours[-1] - history.hours[-2]
    )
    assert alone / rate == pytest.approx(rate_reduction(shares, ratios, exponent), rel=1e-3)
