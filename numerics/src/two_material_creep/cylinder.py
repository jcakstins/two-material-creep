"""A pressurised cylinder whose creep strength varies through the wall (Part C of the Lean
statements): the steady state in closed form, and the time before it by direct integration.

The wall is cut into concentric rings, each uniform. With Norton creep of one exponent `n`,
closed ends and von Mises flow, the steady state is that of bars in parallel in the reduced
stress `σ̄·r^(2/n)`: ring `j` has the share `w_j = (n/2)(a_j^(−2/n) − b_j^(−2/n))` and carries
the reduced stress `c·κ_j`, where `κ_j` is its creep strength and `c` is fixed by the pressure
difference (statements C5 and C6).

The transient model adds isotropic elasticity. It is one-dimensional in the radius: one
displacement per ring edge and one axial strain for the whole section, with constant strain
in each ring.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass

import numpy as np
from creep_numerics._integrate import integrate

from .graded import HardnessProfile

ROOT3 = np.sqrt(3.0)


def ring_weights(edges: Sequence[float], exponent: float) -> np.ndarray:
    """Share of each ring in the steady state: the integral of `r^(−1−2/n)` over the ring
    (statement C6). In a thin wall the shares tend to the thicknesses over the radius."""
    reduced = np.asarray(edges, dtype=float) ** (-2.0 / exponent)
    return 0.5 * exponent * (reduced[:-1] - reduced[1:])


@dataclass(frozen=True)
class SteadyCylinder:
    """The steady state of a cylinder of uniform rings under internal and external pressure,
    with closed ends. Stresses in MPa at any radius inside the wall."""

    edges: np.ndarray
    strengths: np.ndarray  # κ of each ring: its stress for unit creep rate
    exponent: float
    inner_pressure: float
    outer_pressure: float

    @property
    def weights(self) -> np.ndarray:
        return ring_weights(self.edges, self.exponent)

    @property
    def reference(self) -> float:
        """`c`: the reduced stress `σ̄·r^(2/n)` of a ring of unit strength."""
        drop = self.inner_pressure - self.outer_pressure
        return 0.5 * ROOT3 * drop / float(self.weights @ self.strengths)

    @property
    def rate_constant(self) -> float:
        """Equivalent creep strain rate times the radius squared, the same at every radius."""
        return self.reference**self.exponent

    def _ring(self, radius: np.ndarray) -> np.ndarray:
        return np.clip(np.searchsorted(self.edges, radius, side="right") - 1, 0, self.rings - 1)

    @property
    def rings(self) -> int:
        return len(self.strengths)

    def equivalent(self, radius: float | np.ndarray) -> np.ndarray:
        """von Mises stress."""
        radius = np.asarray(radius, dtype=float)
        strength = self.strengths[self._ring(radius)]
        return self.reference * strength * radius ** (-2.0 / self.exponent)

    def radial(self, radius: float | np.ndarray) -> np.ndarray:
        radius = np.asarray(radius, dtype=float)
        ring = self._ring(radius)
        drops = self.reference * self.strengths * self.weights * 2.0 / ROOT3
        at_edges = -self.inner_pressure + np.concatenate(([0.0], np.cumsum(drops)))
        power = -2.0 / self.exponent
        within = self.exponent / ROOT3 * (self.edges[ring] ** power - radius**power)
        return at_edges[ring] + self.reference * self.strengths[ring] * within

    def hoop(self, radius: float | np.ndarray) -> np.ndarray:
        return self.radial(radius) + 2.0 / ROOT3 * self.equivalent(radius)

    def axial(self, radius: float | np.ndarray) -> np.ndarray:
        return self.radial(radius) + self.equivalent(radius) / ROOT3

    def triaxiality(self, radius: float | np.ndarray) -> np.ndarray:
        """Mean stress over von Mises stress (statement C3)."""
        return 1.0 / ROOT3 + self.radial(radius) / self.equivalent(radius)

    def principal_ratio(self, radius: float | np.ndarray) -> np.ndarray:
        """Largest principal stress, the hoop stress, over von Mises stress."""
        return 2.0 / ROOT3 + self.radial(radius) / self.equivalent(radius)

    def equivalent_rate(self, radius: float | np.ndarray) -> np.ndarray:
        """Equivalent creep strain rate (statement C2 with no elastic change)."""
        return self.rate_constant / np.asarray(radius, dtype=float) ** 2

    def outer_hoop_rate(self) -> float:
        """Hoop strain rate of the outer surface: what a diametral measurement records."""
        return 0.5 * ROOT3 * self.rate_constant / self.edges[-1] ** 2


def steady_cylinder(
    edges: Sequence[float],
    strengths: Sequence[float],
    exponent: float,
    inner_pressure: float,
    outer_pressure: float = 0.0,
) -> SteadyCylinder:
    edges, strengths = np.asarray(edges, dtype=float), np.asarray(strengths, dtype=float)
    if len(edges) != len(strengths) + 1 or np.any(np.diff(edges) <= 0.0) or edges[0] <= 0.0:
        raise ValueError("edges must be increasing positive radii, one more than the rings")
    return SteadyCylinder(edges, strengths, exponent, inner_pressure, outer_pressure)


def outer_layer_rings(
    inner_radius: float,
    outer_radius: float,
    profile: HardnessProfile,
    layer_rings: int,
    bulk_rings: int,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Cut a wall with a hardened layer on its outer surface into rings: the ring edges, the
    hardness ratio of each ring at its middle, and which rings make up the layer. As for the
    round bar, the layer goes down to the published depth `profile.depth` in `layer_rings`
    rings; the hardened tail below it has as many rings, and the rest of the wall
    `bulk_rings`."""
    wall = outer_radius - inner_radius
    if profile.depth >= wall:
        raise ValueError("the layer is as deep as the wall")
    reach = min(max(profile.reach(), profile.depth), 0.999 * wall)
    bulk = np.linspace(inner_radius, outer_radius - reach, bulk_rings + 1)
    tail = np.linspace(outer_radius - reach, outer_radius - profile.depth, layer_rings + 1)
    layer = np.linspace(outer_radius - profile.depth, outer_radius, layer_rings + 1)
    edges = np.concatenate((bulk, tail[1:], layer[1:]))
    middle = 0.5 * (edges[:-1] + edges[1:])
    in_layer = np.arange(len(middle)) >= bulk_rings + layer_rings
    return edges, np.asarray(profile.ratio(outer_radius - middle), dtype=float), in_layer


def round_bar_rings(
    radius: float, profile: HardnessProfile, layer_rings: int, core_rings: int
) -> tuple[np.ndarray, np.ndarray]:
    """A solid round bar whose surface carries `profile`, as rings from the axis outwards.
    Returns the ring edges, starting at zero, and the hardness ratio of each ring: one in the
    core, the profile at mid-thickness in the `layer_rings` that cover its reach."""
    reach = min(max(profile.reach(), profile.depth), radius)
    edges = np.concatenate(
        (
            np.linspace(0.0, radius - reach, core_rings + 1)[:-1],
            radius - np.linspace(reach, 0.0, layer_rings + 1),
        )
    )
    middle = 0.5 * (edges[:-1] + edges[1:])
    ratios = np.where(np.arange(len(middle)) < core_rings, 1.0, profile.ratio(radius - middle))
    return edges, ratios


def spindler_factor(
    principal_ratio: float | np.ndarray,
    triaxiality: float | np.ndarray,
    p: float,
    q: float,
) -> np.ndarray:
    """Spindler's multiaxial ductility over the uniaxial ductility:
    `exp(p(1 − σ₁/σ̄) + q(1/2 − 3σₘ/(2σ̄)))`. One for uniaxial tension."""
    return np.exp(
        p * (1.0 - np.asarray(principal_ratio)) + q * (0.5 - 1.5 * np.asarray(triaxiality))
    )


def spindler_free_surface(p: float, q: float) -> float:
    """The factor at a surface with no pressure on it, in the steady state (statement C4)."""
    return float(spindler_factor(2.0 / ROOT3, 1.0 / ROOT3, p, q))


@dataclass(frozen=True)
class CylinderHistory:
    """What happened over a dwell. The last index is time; the first index of the stresses and
    creep strains is the ring, and the values are those at the middle radius of the ring."""

    hours: np.ndarray
    middle: np.ndarray  # middle radius of each ring
    radial: np.ndarray
    hoop: np.ndarray
    axial: np.ndarray
    equivalent: np.ndarray
    equivalent_creep_strain: np.ndarray
    radial_creep_strain: np.ndarray  # with what loading left, if any
    hoop_creep_strain: np.ndarray
    displacement: np.ndarray  # radial displacement of each ring edge
    axial_strain: np.ndarray

    @property
    def triaxiality(self) -> np.ndarray:
        return (self.radial + self.hoop + self.axial) / (3.0 * self.equivalent)

    @property
    def principal_ratio(self) -> np.ndarray:
        """Largest principal stress over von Mises stress."""
        return np.maximum(np.maximum(self.radial, self.hoop), self.axial) / self.equivalent

    @property
    def axial_creep_strain(self) -> np.ndarray:
        """Axial creep strain gained in the dwell: there is no change of volume."""
        sideways = self.radial_creep_strain + self.hoop_creep_strain
        return -(sideways - sideways[:, :1])


def _creep_rings(
    edges: np.ndarray,
    modulus: float,
    poisson: float,
    exponent: float,
    coefficients: Callable[[float], Sequence[float]] | Sequence[float],
    edge_loads: tuple[float, float],
    axial_load: float,
    hours: float,
    axial_inelastic: Sequence[float] | None = None,
) -> CylinderHistory:
    """The solver behind `creep_cylinder` and `creep_round_bar`: uniform rings in generalised
    plane strain, loaded elastically at time zero and then creeping by Norton's law with the
    Levy-Mises flow rule. `edge_loads` are the radial loads on the inner and outer edge, each
    pressure times radius, and `axial_load` is the axial force over 2π. An inner edge at
    radius zero is the axis of a solid bar and does not move. `axial_inelastic` is an axial
    inelastic strain of each ring already there at time zero, with no change of volume: what
    plastic loading has left."""
    rings = len(edges) - 1
    length, middle = np.diff(edges), 0.5 * (edges[:-1] + edges[1:])
    varying = callable(coefficients)
    fixed = None if varying else np.asarray(coefficients, dtype=float)

    lame = modulus * poisson / ((1.0 + poisson) * (1.0 - 2.0 * poisson))
    shear = modulus / (2.0 * (1.0 + poisson))
    elastic = lame * np.ones((3, 3)) + 2.0 * shear * np.eye(3)

    # Strain of ring j from its two edge displacements and the axial strain.
    unknowns = rings + 2
    strain_from = np.zeros((rings, 3, unknowns))
    for j in range(rings):
        strain_from[j, 0, j], strain_from[j, 0, j + 1] = -1.0 / length[j], 1.0 / length[j]
        strain_from[j, 1, j] = strain_from[j, 1, j + 1] = 0.5 / middle[j]
        strain_from[j, 2, rings + 1] = 1.0
    volume = middle * length
    stiffness = np.einsum("jau,ab,jbv,j->uv", strain_from, elastic, strain_from, volume)
    load = np.zeros(unknowns)
    load[0], load[rings] = edge_loads
    load[rings + 1] = axial_load
    free = np.arange(1 if edges[0] == 0.0 else 0, unknowns)
    flexibility = np.zeros((unknowns, unknowns))
    flexibility[np.ix_(free, free)] = np.linalg.inv(stiffness[np.ix_(free, free)])

    # Creep strain is deviatoric: its radial and hoop parts are kept, the axial part follows.
    full = np.array([[1.0, 0.0], [0.0, 1.0], [-1.0, -1.0]])
    creep_load = np.einsum("jau,ab,bc,j->ujc", strain_from, elastic, full, volume)
    solve_creep = np.einsum("uv,vjc->ujc", flexibility, creep_load)
    start = flexibility @ load

    def solve(creep: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        moved = start + np.einsum("ujc,jc->u", solve_creep, creep)
        strain = np.einsum("jau,u->ja", strain_from, moved) - creep @ full.T
        return moved, strain @ elastic

    def flow(stress: np.ndarray, time: float) -> tuple[np.ndarray, np.ndarray]:
        deviator = stress - stress.mean(axis=1, keepdims=True)
        equivalent = np.sqrt(1.5 * np.sum(deviator**2, axis=1))
        coefficient = np.asarray(coefficients(time)) if varying else fixed
        rate = coefficient * equivalent**exponent
        return rate, 1.5 * (rate / equivalent)[:, None] * deviator[:, :2]

    def rates(state: np.ndarray) -> np.ndarray:
        creep = state[: 2 * rings].reshape(rings, 2)
        _, stress = solve(creep)
        rate, components = flow(stress, state[-1])
        return np.concatenate((components.ravel(), rate, [1.0]))

    initial = np.zeros(3 * rings + 1)
    if axial_inelastic is not None:
        initial[: 2 * rings] = np.repeat(-0.5 * np.asarray(axial_inelastic, dtype=float), 2)
    times, states = integrate(rates, initial, hours)
    stress = np.empty((len(times), rings, 3))
    moved = np.empty((len(times), unknowns))
    for k, state in enumerate(states):
        moved[k], stress[k] = solve(state[: 2 * rings].reshape(rings, 2))
    deviator = stress - stress.mean(axis=2, keepdims=True)
    return CylinderHistory(
        hours=times,
        middle=middle,
        radial=stress[:, :, 0].T,
        hoop=stress[:, :, 1].T,
        axial=stress[:, :, 2].T,
        equivalent=np.sqrt(1.5 * np.sum(deviator**2, axis=2)).T,
        equivalent_creep_strain=states[:, 2 * rings : 3 * rings].T,
        radial_creep_strain=states[:, 0 : 2 * rings : 2].T,
        hoop_creep_strain=states[:, 1 : 2 * rings : 2].T,
        displacement=moved[:, : rings + 1].T,
        axial_strain=moved[:, rings + 1],
    )


def creep_cylinder(
    edges: Sequence[float],
    modulus: float,
    poisson: float,
    exponent: float,
    coefficients: Callable[[float], Sequence[float]] | Sequence[float],
    inner_pressure: float,
    outer_pressure: float,
    hours: float,
) -> CylinderHistory:
    """Load a cylinder of uniform rings elastically at time zero, with closed ends, and hold
    the pressures while the rings creep by Norton's law. `coefficients` are the Norton
    coefficients of the rings, or a function of time in hours that returns them (a layer that
    hardens under load)."""
    edges = np.asarray(edges, dtype=float)
    return _creep_rings(
        edges,
        modulus,
        poisson,
        exponent,
        coefficients,
        (inner_pressure * edges[0], -outer_pressure * edges[-1]),
        0.5 * (inner_pressure * edges[0] ** 2 - outer_pressure * edges[-1] ** 2),
        hours,
    )


def creep_round_bar(
    edges: Sequence[float],
    modulus: float,
    poisson: float,
    exponent: float,
    coefficients: Callable[[float], Sequence[float]] | Sequence[float],
    axial_stress: float,
    hours: float,
    axial_inelastic: Sequence[float] | None = None,
) -> CylinderHistory:
    """Load a solid round bar of uniform rings in tension at time zero, to the mean stress
    `axial_stress`, and hold it while the rings creep by Norton's law. `edges` start at zero,
    the axis. Unlike bars in parallel, the rings also hold each other in the radial and hoop
    directions, so a ring that contracts more than its neighbour sets up radial and hoop
    stress. `axial_inelastic` is the plastic strain each ring has from loading."""
    edges = np.asarray(edges, dtype=float)
    if edges[0] != 0.0:
        raise ValueError("the first edge of a solid bar is its axis, at radius zero")
    return _creep_rings(
        edges,
        modulus,
        poisson,
        exponent,
        coefficients,
        (0.0, 0.0),
        0.5 * axial_stress * edges[-1] ** 2,
        hours,
        axial_inelastic,
    )
