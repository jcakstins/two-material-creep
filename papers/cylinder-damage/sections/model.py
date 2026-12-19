"""Section 2, first half: the model."""

from __future__ import annotations

import tabard as tb

from context import Context
from wording import text


def section(paper: Context) -> list:
    return [
        "## Setting: the model and what is known {#sec:model}",
        "### The model {#sec:cylinder}",
        text(
            "A long cylinder has inner radius $a$ and outer radius $b$, closed ends, and",
            "pressures $p_a$ inside and $p_b$ outside. The stresses are radial $sigma_r$, hoop",
            "$sigma_theta$ and axial $sigma_z$, functions of the radius $r$ and of time, with",
        ),
        tb.equation(
            "r (dif sigma_r) / (dif r) = sigma_theta - sigma_r, quad "
            "sigma_r (a) = -p_a, quad sigma_r (b) = -p_b",
            label="eq:equilibrium",
        ),
        text(
            "The radial displacement is $u$, so that the hoop strain is $u \\/ r$ and the",
            "radial strain $dif u \\/ dif r$; the axial strain is the same at every radius.",
            "Creep is incompressible and follows the von Mises stress $overline(sigma)$ and",
            "the stress deviator $s_(i j)$, with Norton's law of one exponent $n$ and a",
            "coefficient $A$ that may vary with radius in any way. The creep strength",
            "$kappa$ is the stress for unit creep rate:",
        ),
        tb.equation(
            "dot(epsilon)_(i j)^c = 3/2 A(r) overline(sigma)^(n-1) s_(i j), quad "
            "kappa (r) = A(r)^(-1 / n)",
            label="eq:flow",
        ),
        text(
            "A carburised layer is a rise of $kappa$ towards the outer surface. In the steady",
            "state the stresses no longer change and the axial strain rate is zero. Elastic",
            "strains, with one Young's modulus $E$ and Poisson's ratio through the wall, enter",
            "only before the steady state (@sec:transient).",
        ),
        text(
            "Creep damage is ductility exhaustion with the equivalent creep strain rate",
            "$dot(overline(epsilon))^c = A overline(sigma)^n$ over a multiaxial ductility.",
            "Spindler's form [@spindler2004] multiplies the uniaxial ductility $epsilon_f$ by a",
            "factor of the largest principal stress $sigma_1$ and the mean stress $sigma_m$:",
        ),
        tb.equation(
            "epsilon_f^* / epsilon_f = exp[p (1 - sigma_1 / overline(sigma)) + "
            "q (1/2 - (3 sigma_m) / (2 overline(sigma)))]",
            label="eq:spindler",
        ),
        text(
            "It is one in uniaxial tension. Three published sets of the constants $p$ and $q$",
            "are used (@tbl:factors); they were fitted to biaxial tests on bulk steel, not on",
            "carburised material.",
        ),
    ]
