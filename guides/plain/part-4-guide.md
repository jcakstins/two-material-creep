# A reader's guide to Part IV

*Creep damage in a carburised cylinder: the mathematics, step by step*

A companion to the paper by **Janis Cakstins**

A guide to Part IV of the series *Machine-checked creep mechanics*, for a reader who knows creep assessment but not proofs. It adds no results: it states each result and walks through its proof. Written by Claude, an AI model made by Anthropic, at the author's request. Where the two differ, the paper is right.

## What the paper claims

The paper has a setting of three known results and six claims of its own. Each is listed here with its equation and with the kind of evidence behind it. Equation numbers are those of the paper.

**The setting, not claimed as new.** A long cylinder, radii a to b, closed ends, Norton creep with one exponent n and a creep strength κ (r) that varies through the wall.

- **Proposition 1.** If σ_z = (σ_r + σ_θ) / 2 at every radius, then ∫_a^b 2 r σ_z d r = p_a a^2 - p_b b^2, the force of the pressures on closed ends (Eq. 4). Proved in Lean (statement C1).
- **Theorem 2.** If |u' + u / r| ≤ M through the wall then |b u(b) - r u(r)| ≤ M (b^2 - r^2) / 2 (Eq. 5). In the steady state the equivalent creep rate at radius r is 2 / √3 times (b / r)^2 times the hoop strain rate of the outer surface (Eq. 6). The inequality is proved in Lean (C2); its use for rates and the factor 2 / √3 are checked by computer algebra.
- **Theorem 3.** In the steady state σ̄ (r) = c κ (r) r^(-2 / n) with c = √3 (p_a - p_b) / (2 W) and W = ∫_a^b κ (s) s^(-1 - 2 / n) d s (Eq. 7); for uniform rings W = Σ_j w_j κ_j (Eq. 8). Lean takes the form c κ r^(-2 / n) as a hypothesis and proves the rest (C5, C6); that this form gives the creep rate c^n / r^2 is checked by computer algebra. The paper did not review the literature on graded cylinders and does not claim the formula.

**The claims.** None of the six was found in the literature searched, which did not cover steady creep of graded cylinders.

- **Proposition 4.** With no axial creep the stress state enters a multiaxial ductility rule through the one ratio σ_r / σ̄, and Spindler's factor is F_0 exp[-(p + 3 q / 2) σ_r / σ̄] (Eq. 10). At a free surface it is F_0, a number fixed by p and q alone; where σ_r ≤ 0 and p + 3 q / 2 ≥ 0 it is at least F_0. Proved in Lean (C3, C4).
- **Proposition 5.** In the steady state with a free outer surface, if κ does not fall from r to the surface, then σ_r (r) / σ̄ (r) ≤ -(n / √3) [1 - (r / b)^(2 / n)] (Eq. 11), with equality for a uniform layer. Lean proves the inequality for σ_r (r) (C7); the division by σ̄ (r) and the case of equality are by computer algebra.
- **Corollary 6.** A uniform layer of strength κ̄ = Σ w_j κ_j / Σ w_j leaves the creep rate and the stresses outside the layer unchanged; within the layer the true von Mises stress of ring j is κ_j / κ̄ times the uniform layer's. No Lean statement of its own: by hand from three Lean statements of Parts II and III. For the published layers the factor at the surface is 1.23 to 1.46, if creep strength follows hardness.
- **Corollary 7.** The time for the surface to reach a given damage, against a tube without a layer and with a surface ductility f times higher, is (1 / f) (W / W_0)^n; the multiaxial factor cancels (Eq. 12). Computer algebra, not Lean.
- **Before the steady state.** The creep strain of the layer ends 0.067 to 0.13 % strain behind what the diameter records, at a reference stress of 100 MPa, and the triaxiality at the surface stays at or below 1 / √3. Observations of a solver, not theorems.
- **A prediction.** ε_θ (b) = (√3 / 2) ((b - x) / b)^2 F d(x) (Eq. 13): cracking that reached the carburised depth at 1.36 to 1.44 % strain in the uniaxial tests would reach it in a tube at a hoop strain of 0.70 to 0.77 %. No test was available to check it.

> **The concepts behind this**
>
> This guide assumes the mechanics and explains the mathematics. If the steady-state cylinder solution, triaxiality or Spindler's factor have faded, the companion *Background* guide in this folder goes through them in textbook order with the literature.

## The model in equations

### Stresses, strains and the creep law

The unknowns are the stresses σ_r, σ_θ, σ_z as functions of r and time, the radial displacement u(r), and one axial strain ε_z for the whole wall (generalised plane strain). Radial equilibrium and the pressures are Eq. (1):

```
r (d σ_r) / (d r) = σ_θ - σ_r,    σ_r (a) = -p_a,    σ_r (b) = -p_b
```

The strains are ε_θ = u / r and ε_r = u', where the prime is the derivative in r. Creep follows Eq. (2), with the deviator s_(i j) and the von Mises stress σ̄:

```
ε̇_(i j)^c = 3 / 2 A(r) σ̄^(n - 1) s_(i j),    κ (r) = A(r)^(-1 / n)
```

The equivalent creep rate is then ε̄̇^c = A σ̄^n = (σ̄ / κ)^n: κ is the stress for unit creep rate, and a carburised layer is a rise of κ towards r = b. The steady state is defined by two conditions: the stresses no longer change, and the axial strain rate is zero. Elastic strains (one E and one ν through the wall) matter only before it. Damage is ductility exhaustion, Ḋ = ε̄̇^c / ε_f^*, with Spindler's factor of Eq. (3) on the uniaxial ductility:

```
ε_f^* / ε_f = exp[p (1 - σ_1 / σ̄) + q (1 / 2 - (3 σ_m) / (2 σ̄))]
```

### What zero axial creep does

The axial creep rate is ε̇_z^c = (3 / 2) A σ̄^(n - 1) s_z with s_z = σ_z - σ_m = (2 σ_z - σ_r - σ_θ) / 3. It is zero exactly when

```
σ_z = (σ_r + σ_θ) / 2
```

Put that into the definitions. The mean stress is σ_m = (σ_r + σ_θ) / 2, the deviators are s_θ = (σ_θ - σ_r) / 2 = -s_r and s_z = 0, and the von Mises stress is

```
σ̄^2 = 3 / 2 (s_r^2 + s_θ^2 + s_z^2) = 3 / 4 (σ_θ - σ_r)^2,    σ̄ = √3 / 2 (σ_θ - σ_r)    for σ_θ > σ_r
```

The hoop creep rate is (3 / 2) A σ̄^(n - 1) s_θ with s_θ = σ̄ / √3, so

```
ε̇_θ^c = √3 / 2 A σ̄^n,    ε̄̇^c = 2 / √3 ε̇_θ^c
```

This is the factor 2 / √3 of Eq. (6).

### The strain rate goes as one over the radius squared

For any displacement field, by the product rule,

```
(d (r u)) / (d r) = u + r u' = r (ε_r + ε_θ)
```

In the steady state the stresses are constant, so the elastic strain rates are zero and the total strain rates are the creep rates. Creep is incompressible, ε̇_r^c + ε̇_θ^c + ε̇_z^c = 0, and the axial rate is zero, so ε̇_r + ε̇_θ = 0. Apply the identity above to the velocity u̇: the derivative of r u̇ is zero, so r u̇ has the same value at every radius, the value b u̇ (b). Dividing by r^2:

```
ε̇_θ (r) = u̇ / r = (b / r)^2 ε̇_θ (b),    ε̄̇^c (r) = 2 / √3 (b / r)^2 ε̇_θ (b)
```

No property of the material was used. Whatever the grading, the bore creeps (b / a)^2 times as fast as the surface: 1.21, 1.56 and 2.25 times for the paper's three tubes.

### The stress of a graded wall

Write the rate just found as ε̄̇^c = c^n / r^2, which defines one constant c for the wall. Norton's law (σ̄ / κ)^n = c^n / r^2 then gives the stress at each radius:

```
σ̄ (r) = c κ (r) r^(-2 / n)
```

Equilibrium fixes c. With σ_θ - σ_r = 2 σ̄ / √3, Eq. (1) becomes

```
(d σ_r) / (d r) = (2 σ̄) / (√3 r) = (2 c) / √3 κ (r) r^(-1 - 2 / n)
```

Integrate from a to b. The left side is σ_r (b) - σ_r (a) = p_a - p_b, the right side is 2 c / √3 times W, so

```
c = (√3 (p_a - p_b)) / (2 W),    W = ∫_a^b κ (s) s^(-1 - 2 / n) d s
```

which is Eq. (7). If the wall is made of uniform rings, ring j from a_j to b_j with strength κ_j, the integral splits at the ring edges, and since -(n / 2) s^(-2 / n) has derivative s^(-1 - 2 / n),

```
W = Σ_j w_j κ_j,    w_j = ∫_(a_j)^(b_j) s^(-1 - 2 / n) d s = n / 2 (a_j^(-2 / n) - b_j^(-2 / n))
```

**The reading as bars in parallel.** The quantity σ̄ r^(2 / n), which the paper calls the reduced stress, equals c κ_j throughout ring j. The equation for c says Σ_j w_j (c κ_j) = √3 (p_a - p_b) / 2. Compare the steady state of bars in parallel in Part II: bar i with area share φ_i carries the stress ρ κ_i for one constant ρ, with Σ_i φ_i (ρ κ_i) equal to the applied stress. The two are the same equations under the replacement

| Bars of Part II | Rings of the cylinder |
|---|---|
| area share φ_i | share w_j |
| stress of bar i | reduced stress σ̄ r^(2 / n) of ring j |
| applied stress | √3 (p_a - p_b) / 2 |
| common creep rate ρ^n | c^n, the equivalent creep rate times r^2 |

so any steady-state statement about bars that holds for arbitrary positive shares holds for rings. For a thin ring of thickness t_j at radius r_j, w_j ≈ t_j r_j^(-1 - 2 / n): in a thin wall the shares are in proportion to the thicknesses.

> **Check it with numbers**
>
> For a wall of one material W = κ w with w = (n / 2) (a^(-2 / n) - b^(-2 / n)), and Eq. (7) at r = b gives σ̄ (b) = √3 (p_a - p_b) / (n [(b / a)^(2 / n) - 1]). Lamé's elastic solution with closed ends gives √3 (p_a - p_b) a^2 / (b^2 - a^2) at the same place. Their ratio, elastic over steady, is n [(b / a)^(2 / n) - 1] / [(b / a)^2 - 1]. With n = 9.82 it is 0.92, 0.81 and 0.68 for b / a = 1.10, 1.25 and 1.50. These are the surface stresses at the start in Table 4 of the paper, 92, 81 and 68 MPa against 100 MPa at the end.

## The mathematics the proofs use

Five ideas carry the proofs. None is deep, but they are not the working tools of an assessment.

### What is assumed of the grading

The Lean statements about the graded wall (C5 and C7) assume that κ is *continuous* on the closed interval from a to b: no jumps. Nothing else is assumed. It need not be smooth, monotone, or given by a formula. Continuity is there for one purpose, so that the integral W exists and the fundamental theorem of calculus can be used on it.

This excludes the case the paper computes with, a wall of uniform rings, where κ jumps at each ring edge. At a jump σ̄ = c κ r^(-2 / n) jumps too, so σ_r, whose slope is 2 σ̄ / (√3 r), has a kink: its slope from the left and its slope from the right differ. A function with a kink has two *one-sided* derivatives there and no derivative, and the Lean hypothesis "the derivative of σ_r at r is 2 σ̄ / (√3 r)" cannot be stated at that point. The paper handles rings by hand: the statements are applied to each ring separately, where κ is constant, and the pieces are joined using the continuity of σ_r across a ring edge. The paper's Appendix B says so for the sum in Eq. (8). The words "varies with radius in any way" in the paper should be read as "in any continuous way in Lean, and in steps by hand".

### Integrating the equilibrium equation from a known end

Every stress result here comes from one move. If a function g has derivative g' on an interval and g' is continuous, then g(b) - g(r) = ∫_r^b g'(s) d s. Take g = σ_r and the reduced equilibrium equation above:

```
σ_r (b) - σ_r (r) = ∫_r^b (2 σ̄ (s)) / (√3 s) d s
```

At a free outer surface σ_r (b) = 0, so σ_r (r) is minus that integral. The value of σ_r at depth is thus a sum over everything *between that depth and the surface*, and of nothing inside it. That is why Proposition 5 needs a condition on κ only from r outwards. Integrating instead from a to b, where both ends are known, gave c.

### Comparing two integrals term by term

If f(s) ≤ g(s) at every s of an interval, then the integral of f is at most the integral of g. This is monotonicity of the integral, and it is the whole of Proposition 5. It turns a statement about each point (the strength at s is at least the strength at r) into a statement about a sum (the radial stress). Two points of care recur. Multiplying an inequality by a negative number reverses it, which is how "the integral is larger" becomes "the radial stress is lower". And dividing by a quantity keeps the direction only if the quantity is known to be positive.

The same comparison can be read as a weighted average. Dividing the integral for σ_r (r) by σ̄ (r) = c κ (r) r^(-2 / n),

```
(σ_r (r)) / (σ̄ (r)) = -2 / √3 ∫_r^b (κ (s)) / (κ (r)) (r / s)^(2 / n) (d s) / s
```

For a wall with no layer the weight κ (s) / κ (r) is one. A layer that hardens outwards puts a weight of at least one on every term. The constant c, the only place where the rest of the wall enters, has cancelled.

### Why an inequality in Lean with equality by computer algebra is the weaker kind of evidence

Three kinds of check appear in the paper, in falling order of strength.

A **Lean proof** is checked by a small program, the kernel, which accepts a theorem only if every step follows from the definitions and three standard axioms. Nothing is taken on trust except the kernel, and the statement itself must be read by a person to see that it says what is wanted.

A **computer-algebra check** asks SymPy to simplify an expression and confirms that the result is zero. The paper has 13 such steps. Each is exact, not numerical, but two things are outside the check: a person or the AI chose the expression and so decided what it means, and the simplifier is a large program with no independent kernel. The steps are also not chained to each other by the machine.

"**By hand**" means ordinary reasoning in the text, checked by no program.

For Proposition 5, Lean proves σ_r (r) ≤ -(n / √3) c κ (r) (r^(-2 / n) - b^(-2 / n)). Eq. (11) as printed is that divided by σ̄ (r), which needs σ̄ (r) > 0, and the claim of equality for a uniform layer is a further statement. Both are one line of algebra and SymPy confirms the line, but the machine-checked theorem is the inequality for σ_r and nothing more.

### What a Lean statement says, read line by line

This is statement C7, the theorem behind Proposition 5, as it stands in the repository, with the line breaks moved to fit the page.

```lean
theorem graded_layer_radial_le {a b n c r : ℝ} {κ σr σe : ℝ → ℝ}
    (ha : 0 < a) (hn : 0 < n) (hc : 0 ≤ c)
    (hκ : ContinuousOn κ (Icc a b))
    (hσe : ∀ r ∈ Icc a b, σe r = c * κ r * r ^ (-(2 / n)))
    (hderiv : ∀ r ∈ Icc a b,
      HasDerivAt σr (2 / Real.sqrt 3 * σe r / r) r)
    (hr : r ∈ Icc a b) (hfree : σr b = 0)
    (hup : ∀ s ∈ Icc r b, κ r ≤ κ s) :
    σr r ≤ -(n / Real.sqrt 3) * (c * κ r) *
      (r ^ (-(2 / n)) - b ^ (-(2 / n)))
```

Everything before the last colon is an assumption, each with a name; what follows that colon is the conclusion. The assumptions in order:

| Name | Meaning |
|---|---|
| `a b n c r` | five real numbers (`ℝ`): the radii, the exponent, the constant c, and the radius r in question |
| `κ σr σe` | three functions of the radius (`ℝ → ℝ`): strength, radial stress, von Mises stress. `σr r` is σ_r (r) |
| `ha`, `hn` | a > 0 and n > 0 |
| `hc` | c ≥ 0: the pressure inside is at least the pressure outside |
| `hκ` | κ is continuous on a ≤ r ≤ b; `Icc a b` is that interval, closed at both ends |
| `hσe` | at every radius of the wall (`∀ r ∈ Icc a b`) σ̄ = c κ r^(-2 / n): the steady state is assumed, not derived |
| `hderiv` | at every radius of the wall σ_r has the derivative 2 σ̄ / (√3 r): equilibrium, with Eq. (9) already put in |
| `hr` | the radius r is in the wall |
| `hfree` | σ_r (b) = 0: the outer surface is free |
| `hup` | at every s from r to b, κ (r) ≤ κ (s): the strength is nowhere below its value at r |
| conclusion | σ_r (r) ≤ -(n / √3) c κ (r) (r^(-2 / n) - b^(-2 / n)) |

Three things can be read off. First, what Lean has checked is that the conclusion follows from the assumptions. That the assumptions describe a tube (the flow rule, incompressibility, plane strain, the route from the three-dimensional problem to `hσe` and `hderiv`) is outside it, as Appendix B of the paper says. Second, `hup` does not ask for κ to rise steadily, only that no point between r and the surface is weaker than the point r. Third, nothing is assumed about the wall inside r. One technical point: Lean's functions are defined for every real number and `HasDerivAt` is the ordinary two-sided derivative, also at r = a and r = b. That asks slightly more than the physics, which knows the stress only inside the wall, and it is the reason for the remark on kinks above.

## Proposition 4: the stress state and the multiaxial ductility factor

**Statement.** With no axial creep and σ_θ > σ_r, Eq. (9) and Eq. (10) hold:

```
σ̄ = √3 / 2 (σ_θ - σ_r),    σ_m / σ̄ = 1 / √3 + σ_r / σ̄,    σ_θ / σ̄ = 2 / √3 + σ_r / σ̄
```

```
ε_f^* / ε_f = F_0 exp[-(p + (3 q) / 2) σ_r / σ̄],    F_0 = exp[-(2 / √3 - 1) p - (√3 - 1) / 2 q]
```

At a surface with no pressure on it the factor is F_0. Where σ_r ≤ 0 and p + 3 q / 2 ≥ 0, the factor is at least F_0.

**Proof, step by step.**

**Step 1.** The von Mises stress was found above. Since σ_θ - σ_r = 2 σ̄ / √3, the hoop stress is σ_θ = σ_r + 2 σ̄ / √3. Divide by σ̄ for the third relation of Eq. (9).

**Step 2.** The mean stress is (σ_r + σ_θ) / 2 = σ_r + σ̄ / √3. Divide by σ̄ for the second.

**Step 3.** With σ_θ > σ_r the axial stress, being their mean, lies between them, so the largest principal stress is σ_1 = σ_θ.

**Step 4.** Put the two ratios into the exponent of Eq. (3), writing ρ = σ_r / σ̄:

```
p (1 - 2 / √3 - ρ) + q (1 / 2 - √3 / 2 - (3 ρ) / 2) = -(2 / √3 - 1) p - (√3 - 1) / 2 q - (p + (3 q) / 2) ρ
```

**Step 5.** The first two terms on the right are ln F_0. At a free surface ρ = 0 and the factor is F_0.

**Step 6.** If ρ ≤ 0 and p + 3 q / 2 ≥ 0, the last term is zero or positive. The exponential function is increasing, so the factor is at least F_0.

Lean checks steps 1 to 3 as C3 and steps 4 to 6 as C4, exactly as stated.

> **Check it with numbers**
>
> For the constants of a ductility that does not depend on rate, p = 0.150 and q = 1.25: ln F_0 = -0.155 × 0.150 - 0.366 × 1.25 = -0.481, so F_0 = 0.618. For (2.38, 1.04) the exponent is -0.749 and F_0 = 0.473; for Rice and Tracey, (0, 1.00), it is -0.366 and F_0 = 0.693. These are the first column of factors in Table 3. At the bore of the plain tube with b / a = 1.25, Proposition 5 with equality gives ρ = -(n / √3) [1 - (a / b)^(2 / n)] = -0.252, so the triaxiality is 0.577 - 0.252 = 0.325 and the factor, with p + 3 q / 2 = 2.03, is 0.618 × e^(0.510) = 1.03: the entries of Table 2.

**What each condition does.**

- *No axial creep* gives σ_z = (σ_r + σ_θ) / 2, without which none of Eq. (9) holds. It is true in the steady state and, for one modulus through the wall, at elastic loading, because Lamé's solution with closed ends has the same property. It is not true in between. This is why the paper turns to a solver for the triaxiality before the steady state.
- σ_θ > σ_r fixes the sign of the square root and makes the hoop stress the largest principal stress. It holds wherever c > 0.
- σ_r ≤ 0 holds through the wall when the pressure is inside. p + 3 q / 2 ≥ 0 holds for all three published sets: it is 3.94, 2.03 and 1.50.
- *A free surface* is what makes ρ = 0. On a surface under pressure ρ = -p_b / σ̄ (b), which does depend on the strength of a layer there.

**What it says and what it does not.** The surface value F_0 contains no property of the tube: not b / a, not n, not κ. So a layer cannot change the multiaxial factor of the surface it sits on. The proposition says nothing about whether Spindler's factor, fitted to biaxial tests on bulk steel, applies to carburised material.

## Proposition 5: a graded layer does not raise the triaxiality

**Statement.** In the steady state with a free outer surface, let κ (s) ≥ κ (r) for every s from r to b. Then Eq. (11) holds,

```
(σ_r (r)) / (σ̄ (r)) ≤ -n / √3 [1 - (r / b)^(2 / n)]
```

with equality if κ is uniform from r to b.

**Proof, step by step.** The paper's proof is two lines; these are the steps inside it.

**Step 1.** *Integrate from the free surface.* As above, with σ_r (b) = 0:

```
σ_r (r) = -2 / √3 ∫_r^b (σ̄ (s)) / s d s = -(2 c) / √3 ∫_r^b κ (s) s^(-1 - 2 / n) d s
```

**Step 2.** *Compare the integrands.* For s between r and b, κ (s) ≥ κ (r) by assumption and s^(-1 - 2 / n) > 0, so κ (s) s^(-1 - 2 / n) ≥ κ (r) s^(-1 - 2 / n). By monotonicity of the integral, and with the integral of s^(-1 - 2 / n) already found for a ring,

```
∫_r^b κ (s) s^(-1 - 2 / n) d s ≥ κ (r) n / 2 (r^(-2 / n) - b^(-2 / n))
```

**Step 3.** *Multiply by* -2 c / √3, which is zero or negative because c ≥ 0. The inequality reverses:

```
σ_r (r) ≤ -n / √3 c κ (r) (r^(-2 / n) - b^(-2 / n))
```

This is the conclusion of the Lean statement C7. Lean's own proof takes exactly these steps: the integral form from C5, the comparison by a library lemma on monotonicity of integrals, and the ring integral from C6.

**Step 4.** *Divide by* σ̄ (r) = c κ (r) r^(-2 / n). This is positive when c > 0 and κ (r) > 0, so the direction is kept, and (r^(-2 / n) - b^(-2 / n)) / r^(-2 / n) = 1 - (r / b)^(2 / n). That is Eq. (11).

**Step 5.** *Equality.* If κ (s) = κ (r) for all s from r to b, step 2 is an equality and so is everything after it.

Steps 4 and 5 are the part checked by computer algebra and not in Lean. Step 4 needs c > 0, a pressure difference actually applied, where the Lean statement has c ≥ 0.

**Reading the result.** The right side of Eq. (11) contains n and r / b and nothing else. It is the value of σ_r / σ̄ at radius r in a wall of one material. By Eq. (9) the triaxiality is 1 / √3 + σ_r / σ̄, so:

- a uniform outer layer of any strength has, at each depth within itself, exactly the triaxiality of the plain wall;
- a layer whose strength does not fall towards the surface has that triaxiality or less;
- by Proposition 4, with p + 3 q / 2 ≥ 0, its ductility factor is that of the plain wall at the same depth or more.

For a thin layer, (r / b)^(2 / n) = (1 - x / b)^(2 / n) ≈ 1 - 2 x / (n b) at depth x = b - r, and the right side is about -2 x / (√3 b): the exponent n drops out to first order.

> **Check it with numbers**
>
> Take the layer of 138 µm on the tube with b / a = 1.25, where b = 15 mm. At the carburised depth x / b = 0.0092 and -2 x / (√3 b) = -0.0106; the exact right side is -0.0107. The triaxiality of the plain wall at that depth is 0.577 - 0.011 = 0.567, inside the range 0.566 to 0.575 that Table 2 gives over the four layers. With a graded layer Table 2 gives 0.561 to 0.574: lower, as the proposition requires, and only in the third decimal place.

**What each condition does, and what fails without it.**

- *The steady state* supplies σ̄ = c κ r^(-2 / n). Before the steady state the stress in the layer has another form and the proof does not start.
- *The free outer surface* supplies σ_r (b) = 0. With a pressure p_b outside, step 1 gains the term -p_b, and after step 4 the right side gains -p_b / σ̄ (r), which depends on the strength of the layer. The bound then no longer has the form "the value of the plain wall".
- *Strength not falling from* r *to the surface* is used in step 2 and nowhere else. If instead the strength nowhere exceeds κ (r) between r and the surface (a softened surface), step 2 holds with the inequality the other way and so does the conclusion: such a layer raises the triaxiality within itself. The paper does not treat that case.
- c ≥ 0, pressure inside. With the pressure difference reversed, step 3 does not reverse the inequality.
- *Continuity of* κ is needed by Lean for the integral. For a layer of uniform rings that step up towards the surface the same four steps go through ring by ring, by hand.

**Limits.** The proposition compares ratios at the same radius. It does not say the stresses are the same: the von Mises stress in a hard layer is about double (Table 1). And it is a statement about the steady state only.

## Corollary 6: the equivalent uniform layer in a tube

**Statement.** Let the layer consist of rings j with strengths κ_j and shares w_j, and replace it by one uniform layer over the same radii with the strength

```
κ̄ = (Σ_j w_j κ_j) / (Σ_j w_j)
```

the sums over the layer. Then (i) the creep rate at every radius and all stresses outside the layer are unchanged; (ii) within the layer, the true von Mises stress of ring j is κ_j / κ̄ times that of the uniform layer at the same radius; (iii) with a uniaxial ductility that falls as stress to the power m_1, the true damage rate there is (κ_j / κ̄)^(m_1) times the uniform layer's.

**Proof, step by step.**

**Step 1.** *The share of the merged layer is the sum of the shares.* Adjacent rings have b_j = a_(j + 1), so in Σ_j w_j = (n / 2) Σ_j (a_j^(-2 / n) - b_j^(-2 / n)) all inner terms cancel in pairs, leaving the share of one ring from the inner edge of the layer to b.

**Step 2.** *W is unchanged.* The merged layer contributes κ̄ Σ_j w_j = Σ_j w_j κ_j to W, which is what the rings contributed.

**Step 3.** *So c is unchanged*, since c = √3 (p_a - p_b) / (2 W). The creep rate c^n / r^2 is unchanged at every radius. Outside the layer σ̄ = c κ r^(-2 / n) is unchanged, and σ_r, which is -p_a plus an integral from the bore that has not yet reached the layer, is unchanged too; σ_θ and σ_z follow from Eq. (9). This is (i).

**Step 4.** *Within the layer* the true stress is c κ_j r^(-2 / n) and the uniform layer's is c κ̄ r^(-2 / n) with the same c. Their ratio is κ_j / κ̄. This is (ii).

**Step 5.** *Damage.* The two layers have the same creep rate at the same radius. If the ductility is proportional to σ̄^(-m_1) at a given rate, the ductilities are in the ratio (κ_j / κ̄)^(-m_1) and the damage rates in the inverse ratio. This is (iii).

In Lean, steps 2 to 5 are the statements G1 and G2 of Part II and D5 of Part III. They were proved for bars with any positive shares φ_i, and by the table of the previous section they apply with φ_i replaced by w_j. What is by hand is that replacement, step 1, and the cutting of the integral W at the ring edges. The corollary has no Lean statement of its own.

*Figure, in the PDF of this guide and in the paper: The figure of the paper: von Mises stress in the outer part of the wall of the tube with a radius ratio of 1.25, as a ratio to the same tube without a layer at the same depth, for the High Mn layer of 138 µm, graded (error-function profile) and as its equivalent uniform layer. Beyond the layer the two curves coincide, which is statement (i); at the surface the graded curve is above the uniform one by the ratio of statement (ii).*

> **Check it with numbers**
>
> For the layer of the figure with a linear hardness profile, the stored results give a strength at the surface of 1.32 times the mean κ̄. With the published stress exponent of the ductility, m_1 = 4.33, the damage rate at the surface is 1.32^(4.33) = 3.3 times the uniform layer's. Over the four layers and three profile shapes the paper's ranges are 1.23 to 1.46 for the stress and, from 1.23^(4.33) and 1.46^(4.33), 2.5 to 5.1 for the damage rate.

**What each condition does.**

- *One exponent n through the wall* is what makes the reduced stress σ̄ r^(2 / n) uniform in a ring and W a plain weighted sum. With different exponents in layer and bulk the equivalence fails, as it does for bars.
- *The mean must be taken with the shares w_j*, not with the thicknesses. For the paper's walls the two means differ by at most 0.1 %.
- *Statement (iii) is about the uniaxial ductility only.* The multiaxial factor within the graded and the uniform layer is not the same, because σ_r / σ̄ differs slightly between them; Table 2 puts the difference at a few per cent. The corollary does not include it.
- *The numbers 1.23 to 1.46* assume that creep strength is proportional to hardness and one of three assumed profile shapes. The corollary itself assumes neither.

## Corollary 7: damage at the surface

**Statement.** Let the uniaxial ductility be d(r), a property of the depth. In the steady state, Eq. (12):

```
t_layer / t_plain = 1 / f (W / W_0)^n,    (Ḋ (b)) / (Ḋ (a)) = (a / b)^2 (d(a) F(a)) / (d(b) F_0)
```

The first is the time for the outer surface to reach a given damage, over that of the same tube without a layer (W_0 in place of W) and with a surface ductility f times higher. F(a) is the factor of Eq. (10) at the bore.

**Proof, step by step.**

**Step 1.** The damage rate at radius r is the creep rate of Eq. (8) over the multiaxial ductility:

```
Ḋ (r) = 1 / (d(r) F(r) r^2) [(√3 (p_a - p_b)) / (2 W)]^n
```

**Step 2.** In the steady state this is constant in time, so the time to a damage D^* at the surface is D^* / Ḋ (b).

**Step 3.** For the tube with a layer, d(b), F(b) = F_0 and W. For the plain tube, f d(b), again F_0 by Proposition 4, and W_0. In the ratio of the two times b^2, the pressure term, d(b) and F_0 cancel, leaving (1 / f) (W / W_0)^n.

**Step 4.** For the second expression divide Ḋ (b) by Ḋ (a) in the same tube: the bracket cancels and F(b) = F_0.

All of this is algebra on Theorem 3 and Proposition 4; SymPy confirms the first ratio and none of it is in Lean.

> **Check it with numbers**
>
> (W / W_0)^n is the factor by which the layer lowers the creep rate, 1.05 to 1.39 in Table 1. With the ductility of the layer 3.5 times below the bulk's, f = 3.5 and the time ratio is 1.05 / 3.5 to 1.39 / 3.5, that is 0.30 to 0.40, as the paper states. For the surface against the bore of the plain tube with b / a = 1.25 and the constants (0.150, 1.25): (a / b)^2 = 0.64, F(a) = 1.03 and F_0 = 0.618 give 0.64 × 1.03 / 0.618 = 1.07, inside the 1.0 to 1.1 of Table 3. With the layer of the figure the stored result is 3.8, close to 3.5 times that, inside the 3.6 to 4.0.

**What each condition does.**

- *Ductility as a property of depth.* Here d does not depend on stress or rate, unlike the ductility of Corollary 6, statement (iii). The two corollaries use different ductility models and should not be combined without care.
- *A free surface* makes the factor F_0 in both tubes, which is the cancellation. On a pressurised surface it would not cancel.
- *The steady state from the start.* The time ratio ignores the period before the steady state, during which the layer creeps more slowly than the formula says (next section).

**Reading the result.** The strength of the layer appears only in (W / W_0)^n. A strong layer protects itself only by slowing the whole wall, a factor of 1.1 to 1.4 here, against a loss of ductility taken as 3.5.

## Before the steady state: what the solver shows

**What is solved.** The wall is cut into uniform rings. The unknowns are the radial displacement of each ring edge and the one axial strain. In each ring the total strain is ε_r = Δ u / Δ r, ε_θ = u / r at mid-thickness and ε_z; the stress is Hooke's law, with E = 146000 MPa (the cast as received) and ν = 0.3 (assumed), applied to the total strain less the creep strain; equilibrium with the pressures and the end load is imposed through the stiffness of the rings; and the creep strains grow by Eq. (2), integrated in time by a stiff solver. At time zero this is Lamé's solution. At the end it matches Eq. (7) to within 0.003 % in stress. The layer is uniform, 138 µm deep, 1.75 to 2.27 times as strong as the bulk, and is either there at loading or hardens while the surface creeps by 0.1 % or by 1 %.

**What is reported.** The lag of the surface is defined as what the diameter records by Eq. (6), less the equivalent creep strain of the outermost ring:

```
lag = 2 / √3 (b / r)^2 Δ ε_θ (b) - ε̄^c (r)
```

with Δ ε_θ (b) the hoop strain of the surface gained since loading and r the middle of the outermost ring. Three things were seen in every case of Table 4.

1. The von Mises stress at the surface only rises: from 92, 81 and 68 MPa for the three tubes to 100 MPa without a layer and to 169 to 217 MPa with one.
2. The lag ends at 0.067 to 0.13 % strain with a layer and 0.0072 to 0.027 % without, the same whether the layer was there at loading or formed under load. It is 1.24 to 1.26 times the gain of von Mises stress at the surface over E.
3. The triaxiality at the surface never exceeds its steady value: the highest seen is 0.577 and the lowest 0.529.

The paper states these as observations and gives no derivation.

**Where the multiplier comes from: this guide's explanation, not the paper's.** The paper reports the multiplier 1.24 to 1.26 without a reason. The derivation below is this guide's. It was checked against the paper's solver, as described at the end, and is not machine-checked.

At the outer surface σ_r = 0. At loading and in the steady state alike σ_z = σ_θ / 2 there, so σ̄ = √3 σ_θ / 2 at both ends of the history. Between the two ends the stresses at the surface therefore gain

```
Δ σ_θ = 2 / √3 Δ σ̄,    Δ σ_z = 1 / 2 Δ σ_θ
```

and Hooke's law gives the gains of elastic strain:

```
Δ ε_θ^e = (1 - ν / 2) (Δ σ_θ) / E,    Δ ε_z^e = (1 / 2 - ν) (Δ σ_θ) / E
```

The creep strains are the total gains less these: ε_θ^c = Δ ε_θ - Δ ε_θ^e and ε_z^c = Δ ε_z - Δ ε_z^e, where Δ ε_z is the change of the one axial strain of the tube. With no change of volume, the equivalent creep rate is (2 / √3) times the square root of (ε̇_θ^c)^2 + ε̇_θ^c ε̇_z^c + (ε̇_z^c)^2, which for an axial rate small beside the hoop rate is (2 / √3) (ε̇_θ^c + ε̇_z^c / 2) to first order. So ε̄^c ≈ (2 / √3) (ε_θ^c + ε_z^c / 2). Put these into the definition of the lag at r = b:

```
lag ≈ 2 / √3 (Δ ε_θ^e - 1 / 2 ε_z^c) = (5 - 4 ν) / 3 (Δ σ̄) / E - (Δ ε_z) / √3
```

For ν = 0.3 the first coefficient is 1.27. The second term is small: in the solver the axial strain of the tube changes by 0.01 to 0.04 of Δ σ̄ / E, which brings 1.27 down to the 1.24 to 1.26 of the paper.

*The check.* Four cases were rerun with the paper's solver for this guide: two without a layer (b / a of 1.10 and 1.25) and two with one (b / a of 1.25 and 1.50). The last formula gave the solver's multiplier to within 0.01 in each. With ν set to 0.2 and to 0.45 in place of 0.3, the solver gave 1.35 to 1.39 and 1.06 to 1.07, against (5 - 4 ν) / 3 = 1.40 and 1.07.

*What it explains.* The lag is, to within about 2 %, a difference of elastic strains between two states, the loaded elastic one and the steady one. That is why it depends on the stress the layer gains and hardly on when it gains it. The same relations give the direction of observation 3. The elastic axial strain at the surface is [σ_z - σ_θ / 2 + (1 / 2 - ν) σ_θ] / E, so a rise of hoop stress pushes σ_z below σ_θ / 2 until axial creep restores it, and with σ_r = 0 an axial stress below σ_θ / 2 gives a triaxiality below 1 / √3. In the reruns the axial stress of the outermost ring was at or below the mean of its radial and hoop stresses throughout.

> **Check it with numbers**
>
> For the tube with b / a = 1.25 and no layer the surface gains 100 - 81 = 19 MPa. 19 / 146000 = 0.013 % strain, and 1.25 times that is 0.016 %, the entry of Table 4. With a layer the surface gains 89 to 135 MPa (from 81 to 170 to 216), which gives 0.076 to 0.12 %.

**Limits.** The lags are for 100 MPa and scale with the stress. Loading is elastic with one modulus; a tube carburised first and then loaded beyond yield starts from other stresses. The bounds of Part II on the time before the steady state have no proved counterpart for the cylinder: Theorem 2 bounds the lag by an elastic strain M and does not give its size.

## The prediction: from the uniaxial tests to a tube

**Statement.** Part III read the published crack depths as an effective uniaxial ductility d(x) that rises with depth x below the surface, reaching 1.36 to 1.44 % at the carburised depth. Suppose a slice at depth x of a tube cracks when its equivalent creep strain reaches F d(x). Then the hoop creep strain of the outer surface at which cracking reaches that depth is Eq. (13):

```
ε_θ (b) = √3 / 2 ((b - x) / b)^2 F d(x)
```

**Derivation, step by step.**


**Step 1.** In the steady state Eq. (6) holds at every instant with a factor that does not change in time, so it holds for the strains accumulated: ε̄^c (r) = (2 / √3) (b / r)^2 ε_θ (b).

**Step 2.** Set r = b - x and the left side equal to F d(x), the criterion.

**Step 3.** Solve for ε_θ (b).

The factor √3 / 2 is the conversion from equivalent to hoop strain in plane strain; in the uniaxial test the two are the same. The factor ((b - x) / b)^2 is below one because the slice at depth x creeps faster than the surface. F is taken as F_0: by Proposition 4 it is at least F_0, and by Table 2 it is within a few per cent of it in a thin layer.

> **Check it with numbers**
>
> For the High Mn layer treated for 3000 h at 600 °C, x = 0.138 mm and d(x) = 1.36 %. On the tube with b = 15 mm the geometric factor is 0.866 × (14.862 / 15)^2 = 0.850. With F_0 = 0.618 the product of the two factors is 0.53, and the hoop strain is 0.53 × 1.36 = 0.71 %, inside the 0.70 to 0.72 % of Table 5. Over the three tubes the geometric factor is 0.839 to 0.862; over the three sets of constants F_0 is 0.47 to 0.69, and the predicted hoop strains run from 0.54 to 0.86 %.

**What it rests on.** The paper lists three assumptions, and each is a place where the prediction could fail.

- *Spindler's factor holds in the layer.* The constants were fitted to biaxial tests on bulk steel. The three published sets give 0.54 to 0.86 %, so the choice of constants matters more than anything else in the formula.
- *The effective ductility transfers from a bar to a tube.* d(x) was read from sectioned uniaxial specimens and includes whatever a growing crack does to the stress ahead of it.
- *The steady state.* Step 1 ignores the lag of the previous section. The paper does not combine the two sections. The lags of Table 4, 0.067 to 0.13 % at 100 MPa, are not small beside 0.70 to 0.77 %; a lag of similar size is present in the uniaxial tests from which d(x) was read, and how far the two cancel is not worked out.

It is a prediction and not a result. A sectioned test on a pressurised carburised tube would check it and would tell the three sets of constants apart.

## Supporting results

**Proposition 1 (no axial creep is closed ends).** By the product rule and Eq. (1), d (r^2 σ_r) / d r = 2 r σ_r + r (σ_θ - σ_r) = r (σ_r + σ_θ), which is 2 r σ_z when σ_z is the mean of the other two. Integrating from a to b gives b^2 σ_r (b) - a^2 σ_r (a) = p_a a^2 - p_b b^2, and π times this is the force of the pressures on the end caps. Only equilibrium is used, so the grading is irrelevant. The direction proved is "no axial creep implies the closed-end force". The converse, that a closed-ended tube has no axial creep in the steady state, is taken as part of the definition of the steady state and is not proved.

**Theorem 2 (the diameter records the strain at every depth).** The steady-state part was derived above. The inequality of Eq. (5) covers the time before it, and its proof is a standard comparison. Let |u' + u / r| ≤ M. The function r u - M r^2 / 2 has derivative r (u' + u / r) - M r ≤ 0, and a function whose derivative is nowhere positive does not increase, so its value at b is at most its value at r: b u(b) - r u(r) ≤ M (b^2 - r^2) / 2. The function r u + M r^2 / 2 has a derivative that is nowhere negative, which gives the same bound for r u(r) - b u(b). The two together are Eq. (5), and the Lean proof of C2 takes this route. In the application, creep is incompressible, so ε_r + ε_θ is the elastic volume strain less the axial strain, and M is of the size of an elastic strain. The paper says "an elastic strain"; the change of the axial strain belongs to it as well, and the solver finds that change small.

**Theorem 3 (the steady state of a graded wall).** Derived above. In Lean the form c κ r^(-2 / n) is a hypothesis, and C5 proves from it and the equilibrium equation that σ_r (r) - σ_r (a) = (2 c / √3) ∫_a^r κ (s) s^(-1 - 2 / n) d s and hence Eq. (7) when W != 0; C6 is the integral over a ring. That Norton's law turns this stress into the rate c^n / r^2 that the kinematics requires is checked by computer algebra, and for a power-law grading SymPy confirms that Eq. (7) reduces to the closed form of the thesis.

## Evidence, limits and notation

### What kind of evidence stands behind each result

| Result | Lean | Computer algebra or by hand | Numbers |
|---|---|---|---|
| Proposition 1 | C1, in full | | |
| Theorem 2 | C2: Eq. (5) for a displacement | use for rates; the factor 2 / √3 | |
| Theorem 3 | C5, C6, given the form c κ r^(-2 / n) | that the form gives the rate c^n / r^2; the sum over rings | |
| Proposition 4 | C3, C4, in full | | F_0 = 0.47, 0.62, 0.69 |
| Proposition 5 | C7: the bound on σ_r (r) | division by σ̄ (r); equality | Table 2 |
| Corollary 6 | G1, G2, D5 for any positive shares | the shares w_j in their place | 1.23 to 1.46, closed form |
| Corollary 7 | none | all of it | 3.6 to 4.0; 0.30 to 0.40 |
| Before the steady state | none | none | solver only |
| Eq. (13) | Theorem 2 and Proposition 4 as above | the criterion is an assumption | 0.70 to 0.77 %, untested |

### What the paper does not show

- Nothing is compared with a creep test on a tube. None was available.
- The tube sizes are illustrative: a 3 mm wall with b / a of 1.10, 1.25 and 1.50. The layer is on the outer surface with the pressure inside.
- The hardness profiles are assumed shapes, and creep strength is taken as proportional to hardness. The exponent n is the same in layer and bulk.
- The Lean statements assume the steady-state form of the stress and the reduced equilibrium equation. They do not derive them from a three-dimensional continuum, and they assume a continuous κ.
- The time before the steady state is by a solver only, with elastic loading, one modulus and an assumed Poisson's ratio. Plastic loading, thermal stress and cyclic loading are left out.
- The wall has no cracks in it. Spindler's constants were fitted to bulk steel.
- R5, R6 and internal reports were not available. Novelty is claimed only as "not found in the literature searched", which did not cover steady creep of graded cylinders.

### Notation

| Symbol | Meaning |
|---|---|
| a, b, r | inner radius, outer radius, radius |
| x | depth below the outer surface, b - r |
| p_a, p_b | pressure inside and outside |
| σ_r, σ_θ, σ_z | radial, hoop and axial stress |
| σ̄, σ_m, σ_1 | von Mises stress, mean stress, largest principal stress |
| s_(i j) | stress deviator |
| u, ε_r, ε_θ, ε_z | radial displacement; radial, hoop and axial strain |
| ε̄̇^c | equivalent creep strain rate |
| A(r), n | Norton coefficient and exponent |
| κ (r) | creep strength, A^(-1 / n): the stress for unit creep rate |
| c | the constant of the steady state, √3 (p_a - p_b) / (2 W); the creep rate is c^n / r^2 |
| W, W_0 | ∫_a^b κ (s) s^(-1 - 2 / n) d s, with and without the layer |
| w_j, κ_j | share and strength of ring j |
| κ̄ | mean strength of the layer by the shares |
| p, q | Spindler's constants |
| F, F_0 | Spindler's factor ε_f^* / ε_f, and its value at a free surface |
| d(r), f | uniaxial ductility at a depth; ratio of the surface ductility without a layer to that with one |
| m_1 | stress exponent of the ductility, 4.33 |
| Ḋ | damage rate |
| M | bound on |ε_r + ε_θ| in Theorem 2 |
| E, ν | Young's modulus and Poisson's ratio |
| C1 to C7 | the Lean statements of this part; G1, G2 of Part II and D5 of Part III |

