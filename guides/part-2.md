title: A reader's guide to Part II
subtitle: Stress redistribution in two-material creep: the mathematics, step by step
date: Guide, 19 December 2026
byline: A companion to the paper by **Janis Cakstins**
status: A guide to Part II of *Machine-checked creep mechanics* for a reader who knows creep assessment but not proofs. It adds no results: it states each result in the paper's notation and walks through its proof. Written by Claude, an AI model made by Anthropic, at the author's request. Where the two differ, the paper is right.
---

## What the paper claims

Two bars in parallel, or many, creep under a constant load. The paper asks what can be said about the creep strain and the stress of each bar before the steady state is reached, and then reads published creep tests on pre-carburised Type 316H through the model. Its claims are listed with the kind of evidence behind each: "proved" (machine-checked in Lean), "computer algebra", "solver" (observed in a numerical integration) and "read from tests" (arithmetic on published data). "New" is short for "not found in the literature that was searched", and that search did not reach R5, R6, R66 or the textbooks on creep of structures.

1. **The redistribution allowance (Theorem 8).** Let bar 2 be the bar that starts the dwell at or above its steady-state stress. At every instant $dot(epsilon)^* t <= c_2 (t) <= dot(epsilon)^* t + a^*$ and $dot(epsilon)^* t - a^* <= c_1 (t) <= dot(epsilon)^* t$, with $a^* = Z (sigma_2 (0) - sigma_2^*) \/ E_2$. The creep strain of each bar is never further from the steady-state line than one elastic follow-up strain of the stress that has to be shed. Proved. New.
2. **Any number of bars (Theorem 9).** With $q_i = (sigma_i (0) - sigma_i^*) \/ E_i$, every bar obeys $q_i - q_"max" <= c_i (t) - dot(epsilon)^* t <= q_i - q_"min"$ at every instant, and every stress stays within $E_i (q_"max" - q_"min")$ of its steady-state value. Proved. New, with the caveat that this bound was not searched for separately and the classical bounding theorems for creeping structures may contain it.
3. **The single-point relaxation equation is an upper bound (Theorem 10).** If $sigma_R$ solves the single-point equation with the target stress $sigma_2^*$ and the elastic follow-up factor $Z$, then $sigma_2 (t) <= sigma_R (t)$ throughout the dwell, and the same order holds for the integrals of the creep rate and of any damage rate that does not fall with stress. Proved. New.
4. **Which uniform layer replaces a graded one (Theorem 11, Proposition 12).** The uniform layer with the area mean of the creep strength, $overline(kappa)$, leaves the steady-state creep rate and the load carried by the layer unchanged, and $(overline(A))^(-1\/n) <= overline(kappa) <= (overline(1\/A))^(1\/n)$. Proved. New.
5. **What the published tests need.** A uniform layer of the measured depth explains the five tests on the deeper layer only if it is 1.75 to 2.27 times stronger in creep than the bulk. The earlier creep-rate ratio of 22 gives a reduction of 1.30, inside the scatter of the as-received tests. No credible layer strength explains the one test on the shallow layer. Read from tests.
6. **The allowance for a thin layer.** $a^* approx P (tau - rho) \/ E_2$: the elastic strain of the mean stress times the difference of the tensile ratio and the creep strength ratio. The published values allow either sign. Computer algebra for the limit, solver for its accuracy, read from tests for the range.
7. **Creep strength in proportion to hardness.** With nothing fitted this accounts for most or all of the measured reduction after the heavier treatment and not for the other two conditions. Read from tests, with assumed hardness profiles.
8. **The scene (Lemma 1 to Proposition 7).** One relaxation equation, one-way movement of the stresses, the Norton steady state, displacement control. Known, or a few lines from the model. Proved, except two parts named in Section 10.

::: note The concepts behind this
This guide assumes the mechanics and explains the mathematics. If the two-bar steady state, elastic follow-up or ductility exhaustion have faded, the companion *Background* guide in this folder goes through them in textbook order with the literature.
:::

## The model in equations

### Two bars

Bar $i$ has Young's modulus $E_i$, share $phi_i$ of the total cross-section, stress $sigma_i (t)$, creep law $f_i$ (creep strain rate as a function of stress) and creep strain $c_i (t)$ accumulated in the dwell. In the application bar 1 is the bulk and bar 2 the layer. The model is the paper's Eq. (1): equilibrium, compatibility, the creep law of each bar, and the start.

::: equation
phi_1 sigma_1 + phi_2 sigma_2 = P, quad sigma_1 / E_1 + c_1 = sigma_2 / E_2 + c_2 + m, quad D^+ c_i = f_i (sigma_i), quad c_i (0) = 0
:::

$P$ is the mean stress, the load over the whole section. $D^+$ is the right derivative with respect to time (Section 3.2). $m$ is the mismatch strain: the amount by which the stress-free length of bar 2 exceeds that of bar 1 at the start of the dwell, as a strain. After purely elastic loading $m = 0$. Plastic strain on loading, a difference in thermal expansion and a residual stress all enter through $m$, so one number carries the whole history before the dwell.

### From four equations to one

The step that everything else rests on is the elimination of $sigma_1$. Equilibrium gives $sigma_1 = (P - phi_2 sigma_2) \/ phi_1$. Put that into compatibility:

::: equation
(P - phi_2 sigma_2) / (phi_1 E_1) + c_1 = sigma_2 / E_2 + c_2 + m
:::

Collect the terms in $sigma_2$ on the left:

::: equation
sigma_2 (1 / E_2 + phi_2 / (phi_1 E_1)) = P / (phi_1 E_1) - m - (c_2 - c_1)
:::

The bracket is $Z \/ E_2$ with $Z = 1 + (phi_2 E_2) \/ (phi_1 E_1)$, because $1 \/ E_2$ times $Z$ is $1 \/ E_2 + phi_2 \/ (phi_1 E_1)$. Dividing by it gives the paper's Eq. (3):

::: equation
sigma_2 (t) = sigma_2 (0) - E_2 / Z (c_2 (t) - c_1 (t)), quad sigma_2 (0) = E_2 / Z (P / (phi_1 E_1) - m)
:::

The start value is the same expression at $t = 0$, where both creep strains are zero. For elastic loading, $m = 0$, it reduces to $sigma_2 (0) = P E_2 \/ (phi_1 E_1 + phi_2 E_2)$, the usual division of load by stiffness. Eq. (3) uses equilibrium and compatibility only. It holds whatever the creep behaviour is, primary creep included, and it is the identity that Theorem 8 turns into a bound.

Now take the right derivative of Eq. (3) and use the creep laws, $D^+ c_2 - D^+ c_1 = f_2 (sigma_2) - f_1 (sigma_1)$, with $sigma_1$ written in terms of $sigma_2$ once more. This is the paper's Eq. (4):

::: equation
D^+ sigma_2 = - E_2 / Z thin h(sigma_2), quad h(s) = f_2 (s) - f_1 ((P - phi_2 s) / phi_1)
:::

This is Proposition 2. It has the form of the relaxation equation for one material point with modulus $E_2$, follow-up factor $Z$ and "creep law" $h$, the difference of the two creep rates. $Z$ is the classical elastic follow-up factor of bar 2 beside an elastic bar 1. For the layer of the published tests, 7.7 % of the section with equal moduli, $Z = 1 + 0.077 \/ 0.923 = 1.08$: the layer relaxes almost at fixed strain. With the labels exchanged the bulk has $Z$ of about 13 and is almost under load control.

Two properties of $h$ are used again and again. First, $h$ is non-decreasing in $s$ whenever both creep laws are: raising $s$ raises $f_2 (s)$, and it lowers the stress of bar 1, which lowers $f_1$, which raises $- f_1$. Second, a steady-state stress $sigma_2^*$ is a zero of $h$: there both bars creep at one rate, written $dot(epsilon)^* = f_2 (sigma_2^*) = f_1 (sigma_1^*)$ with $sigma_1^* = (P - phi_2 sigma_2^*) \/ phi_1$.

### Many bars, and Norton creep

A graded layer is cut into slices, each a bar. Bars $i = 1, ..., N$ share one total strain $epsilon(t)$ and the load (the paper's Eq. (2)):

::: equation
sigma_i / E_i + c_i + m_i = epsilon, quad sum_i phi_i sigma_i = P, quad D^+ c_i = f_i (sigma_i)
:::

When every bar creeps by Norton's law $A_i sigma^n$ with one exponent, the steady state is explicit (Eq. (5), Proposition 7). Write $kappa_i = A_i^(-1\/n)$, the stress that bar $i$ needs for unit creep rate, its creep strength. Equal rates mean $sigma_i^* \/ kappa_i$ is the same for every bar, and the load fixes that common value:

::: equation
sigma_i^* = (P kappa_i) / (sum_j phi_j kappa_j), quad dot(epsilon)^* = (P / (sum_j phi_j kappa_j))^n
:::

For two bars this is Proposition 5(i): with $rho = kappa_2 \/ kappa_1 = (A_1 \/ A_2)^(1\/n)$, the creep strength ratio, $sigma_1^* = P \/ (phi_1 + phi_2 rho)$ and $sigma_2^* = rho sigma_1^*$.

## The mathematics the proofs use

### What is assumed of a creep law

Three conditions on a creep law appear in the paper, and it matters which one a result uses.

*A function of stress alone.* The creep rate at an instant is fixed by the stress at that instant: $D^+ c_i = f_i (sigma_i)$. This is secondary creep. It excludes primary creep in either hardening form, tertiary creep, and any dependence on damage. Every bound in the paper uses it. The identity Eq. (3) does not.

*Non-decreasing.* If $s <= s'$ then $f(s) <= f(s')$. Lean calls this `Monotone`. It allows a flat stretch (a threshold stress), a jump, any exponent, and two unrelated laws in the two bars. It excludes only a rate that falls as stress rises. Proposition 2 to Proposition 4 and Theorems 8, 9 and 10 assume this and nothing more, so they are not results about Norton's law.

*Strictly increasing.* If $s < s'$ then $f(s) < f(s')$. Only the convergence statement, Theorem 3(ii), asks for it. Without it $h$ can be zero over a whole interval of stresses. The stress then stops at the upper end of that interval, and "the" steady-state stress is not one number.

Two conditions that textbooks on differential equations usually ask for are absent. The creep law need not be continuous, and it need not be *Lipschitz*, which means that its slope is bounded: $abs(f(s) - f(s')) <= K abs(s - s')$. The Lipschitz condition is what the standard theorems use to show that a differential equation has exactly one solution. The paper never constructs a solution: each theorem takes a stress history that satisfies the model as given and shows what must be true of it. The theorems therefore say "any solution obeys this bound", and not that a solution exists or is the only one.

### The right derivative

The right derivative of a function $u$ at time $t$ looks forward only:

::: equation
D^+ u(t) = lim_(delta -> 0^+) (u(t + delta) - u(t)) / delta
:::

Where the ordinary derivative exists the two are equal, so nothing is lost by using $D^+$. Two things are gained. At $t = 0$ there is no "before": the dwell starts there. And a function with a corner is allowed: $u(t) = abs(t - 1)$ has $D^+ u = -1$ before $t = 1$ and $D^+ u = 1$ from $t = 1$ on, and no ordinary derivative at the corner. A creep law with a jump gives a creep strain with such a corner.

The model also asks that each $c_i$ be continuous on $[0, T]$, and by Eq. (3) the stresses then are too.

### The comparison principle

This is the paper's Lemma 1, proved and machine-checked in Part I. The paper calls it the one tool of the proofs.

::: note Lemma 1 (comparison principle)
Let $u$ and $v$ be continuous on $[0, T]$ with right derivatives on $[0, T)$. If $u(0) <= v(0)$, and $D^+ u(t) <= D^+ v(t)$ at every instant at which $u(t) > v(t)$, then $u <= v$ on $[0, T]$.
:::

Read it as a race: $u$ starts at or behind $v$, and whenever $u$ is ahead it is not the faster, so $u$ is never ahead. The rates are compared only at instants at which $u$ is above $v$. That is what makes the lemma usable: to bound a stress from above, one supposes it is above the bound and looks at the rates there.

*A small example.* Let $u$ be a stress relaxing at fixed strain, $D^+ u = - k u^n$ with $u(0) = 1$ and $k > 0$, and let $v = 1$. At an instant with $u > 1$ the rate of $u$ is negative and that of $v$ is zero. So $u <= 1$ throughout: a relaxing stress never exceeds its start value. The equation was not solved.

*Why the lemma is true.* The naive argument is: at the first instant at which $u$ gets ahead, it would have to be the faster. That is the right idea but not a proof, because "not faster" allows "equally fast", and two functions can be equal with equal rates at one instant and still separate, as $u(t) = t^2$ and $v = 0$ do at $t = 0$. (The lemma is not contradicted: its hypothesis fails at every later instant, where $u > v$ and $D^+ u = 2t > 0 = D^+ v$.) The proof in Lean avoids the difficulty with a fence. For a small $epsilon > 0$ compare $u$ with $v(t) + epsilon (1 + t)$, which starts strictly above $u$ and rises strictly faster than $v$. If $u$ ever touched the fence it would be above $v$ there, hence not faster than $v$, hence strictly slower than the fence, and a function cannot pass a fence that it meets while strictly slower. So $u(t) <= v(t) + epsilon (1 + t)$ for every $epsilon > 0$, and letting $epsilon$ shrink to zero gives $u <= v$.

The lemma compares two given functions, which need not solve the same equation or any equation. That is why no Lipschitz condition appears.

### Barriers: what a solution cannot cross

The commonest use of the lemma takes one of the two functions to be something simple: a constant, a straight line, or the solution of an easier equation. That function is then a barrier. Theorem 3(i), which every later proof uses, is the first case.

*Theorem 3(i): if $sigma_2 (0) >= sigma_2^*$ then $sigma_2 (t) >= sigma_2^*$ throughout, and $sigma_2$ never increases.* Take $u = sigma_2^*$, a constant, and $v = sigma_2 (t)$. At the start $u <= v$ by hypothesis. At an instant with $u > v$, that is $sigma_2 < sigma_2^*$, the function $h$ is non-decreasing, so $h(sigma_2) <= h(sigma_2^*) = 0$, and by Eq. (4) $D^+ sigma_2 = - (E_2 \/ Z) h(sigma_2) >= 0 = D^+ u$. Lemma 1 gives $sigma_2^* <= sigma_2 (t)$ at every instant. Now use that: $h(sigma_2) >= h(sigma_2^*) = 0$, so $D^+ sigma_2 <= 0$ throughout and the stress never rises. The statements for bar 1 follow from equilibrium, since $sigma_1 = (P - phi_2 sigma_2) \/ phi_1$ moves the opposite way: it never falls and never exceeds $sigma_1^*$.

The constant $sigma_2^*$ is itself a solution of Eq. (4), and the argument says that another solution cannot cross it. The range $[sigma_2^*, sigma_2 (0)]$ is what is called an invariant region: a solution that starts in it stays in it.

If instead $sigma_2 (0) < sigma_2^*$, then by equilibrium bar 1 starts above its own steady-state stress, and by Theorem 3(iii) exchanging the labels gives the same model with $-m$ for $m$. The hypothesis is a choice of labels, not a restriction.

### Convex functions, Jensen's inequality and power means

A function $g$ is convex if its graph lies below its chords, for instance if its second derivative is positive. Jensen's inequality says that for a convex function the mean of the values is at least the value at the mean, for any weights that are positive and add to one:

::: equation
sum_i w_i thin g(x_i) >= g(sum_i w_i x_i)
:::

For a concave function it is reversed. The power-mean inequality is the case $g(x) = x^n$ with $n >= 1$: the mean of the $n$-th powers is at least the $n$-th power of the mean.

This is the whole content of "which average". With $n$ near 10 the creep coefficient $A = kappa^(-n)$ is a very convex function of the creep strength, so means of $kappa$, of $A$ and of $1 \/ A$ differ greatly. An illustration of this guide, not from the paper: two slices of equal area with strengths 1 and 2 times that of the bulk and $n = 9.82$. The mean strength is 1.5. The mean of $A$ is dominated by the weak slice and corresponds to a strength of 1.07. The mean of $1 \/ A$ is dominated by the strong slice and corresponds to 1.86. Proposition 12 says the order is always this one.

### Reading "at every instant"

The bounds of Theorems 8, 9 and 10 are stated "at every instant $t$ of the dwell", for a dwell of any length $T$. That is a statement for each $t$ separately, not an average and not a statement about long times. Three other kinds of statement in the paper are not such bounds.

- Theorem 3(ii), $sigma_2 (t) -> sigma_2^*$, is a limit: for any tolerance there is a time after which the stress stays within it. It gives no rate and no time.
- Proposition 5(iii), the time constant, is a linearisation near the steady state with no stated error.
- "Let $sigma_2^*$ be a steady-state stress" makes the existence of a steady state a hypothesis.

### What Lean checks, and how to read a statement

Lean is a proof checker. A theorem in Lean is a formal sentence, and its proof is a sequence of steps that a program verifies against the rules of logic and a verified library of mathematics. If the file compiles, the sentence follows from its hypotheses. Lean does not check that the model describes steel, that the sentence says what the paper's prose says, or anything about the solver or the test data. The second is checked by reading. Here is the statement behind Theorem 8 (S2 in `lean/TwoMaterialCreep/TwoBar.lean`, line breaks changed).

Four conventions are enough to read it. The brackets before the last colon introduce the objects and then the hypotheses, each hypothesis with a name, and what follows that colon is the conclusion. `∀ t ∈ Icc 0 T` is "for every $t$ in the closed interval $[0, T]$". The sign `∧` is "and". A function is applied to its argument without brackets, so `f₂ sstar * t` is $f_2 (sigma_2^*) t$, the steady-state line $dot(epsilon)^* t$.

```
theorem twoBar_creepStrain_bounds
    {E₁ E₂ φ₁ φ₂ P m T sstar : ℝ} {f₁ f₂ σ₁ σ₂ c₁ c₂ : ℝ → ℝ}
    (hE₁ : 0 < E₁) (hE₂ : 0 < E₂) (hφ₁ : 0 < φ₁) (hφ₂ : 0 < φ₂)
    (hf₁ : Monotone f₁) (hf₂ : Monotone f₂)
    (hss : redistLaw φ₁ φ₂ f₁ f₂ P sstar = 0)
    (hstart : sstar ≤ startStress E₁ E₂ φ₁ φ₂ P m)
    (h : IsTwoBar E₁ E₂ φ₁ φ₂ f₁ f₂ P m T σ₁ σ₂ c₁ c₂) :
    ∀ t ∈ Icc 0 T,
      f₂ sstar * t ≤ c₂ t ∧
      c₂ t ≤ f₂ sstar * t + followUp E₁ E₂ φ₁ φ₂ / E₂ *
        (startStress E₁ E₂ φ₁ φ₂ P m - σ₂ t) ∧
      f₂ sstar * t - followUp E₁ E₂ φ₁ φ₂ / E₂ *
        (startStress E₁ E₂ φ₁ φ₂ P m - σ₂ t) ≤ c₁ t ∧
      c₁ t ≤ f₂ sstar * t
```

| Lean | Reads as |
|---|---|
| `{... : ℝ}` | Real numbers, with no values assumed: the moduli, the shares, the mean stress, the mismatch strain, the length of the dwell and a candidate steady-state stress `sstar`, which is $sigma_2^*$. |
| `{... : ℝ → ℝ}` | Functions from real numbers to real numbers: the two creep laws (stress to rate) and the four histories (time to stress, time to creep strain). |
| `hE₁` to `hφ₂` | Hypotheses, each with a name. Moduli and shares are positive. |
| `hf₁`, `hf₂` | `Monotone`: each creep law is non-decreasing. This is all that is assumed of it. |
| `hss` | $h(sigma_2^*) = 0$, with `redistLaw` the function $h$ of Eq. (4): `sstar` is a steady-state stress. |
| `hstart` | $sigma_2^* <= sigma_2 (0)$, with `startStress` the formula for $sigma_2 (0)$ in Eq. (3). |
| `h` | `IsTwoBar`: the histories satisfy the model Eq. (1) on $[0, T]$. That is equilibrium, compatibility, zero creep strain at the start, continuity, and the right derivative of each creep strain equal to its creep law. A solution is assumed, not constructed. |
| `followUp` | `followUp ... / E₂ * (startStress ... - σ₂ t)` is $Z (sigma_2 (0) - sigma_2 (t)) \/ E_2$, which is $a(t)$. |

The conclusion is four inequalities joined by `∧`, and line by line it is the paper's Eq. (6). Each result of the paper is tied to its Lean statements in the paper's Appendix B, and the full text of every statement is in `docs/statements.md` in the repository.

## Theorem 8: the redistribution allowance

### Statement

Let $sigma_2 (0) >= sigma_2^*$ and $dot(epsilon)^* = f_2 (sigma_2^*)$. Then at every instant of the dwell (the paper's Eq. (6))

::: equation
dot(epsilon)^* t <= c_2 (t) <= dot(epsilon)^* t + a(t), quad dot(epsilon)^* t - a(t) <= c_1 (t) <= dot(epsilon)^* t, quad a(t) = Z / E_2 (sigma_2 (0) - sigma_2 (t))
:::

and since the stress of bar 2 never falls below $sigma_2^*$, $a(t)$ never exceeds the redistribution allowance

::: equation
a^* = Z / E_2 (sigma_2 (0) - sigma_2^*)
:::

### Proof, step by step

*Step 1: where the stresses are (barrier, Section 3.4).* By Theorem 3(i), $sigma_2 (t) >= sigma_2^*$ and $sigma_1 (t) <= sigma_1^*$ at every instant.

*Step 2: the rates (non-decreasing creep laws).* Because $f_2$ is non-decreasing, $D^+ c_2 = f_2 (sigma_2) >= f_2 (sigma_2^*) = dot(epsilon)^*$. Because $f_1$ is non-decreasing, $D^+ c_1 = f_1 (sigma_1) <= f_1 (sigma_1^*) = dot(epsilon)^*$. Bar 2 creeps at least as fast as the steady state at every instant and bar 1 at most as fast.

*Step 3: from rates to strains (comparison principle).* A statement about rates at every instant has to be turned into a statement about the strains. Take $u = dot(epsilon)^* t$ and $v = c_2 (t)$. Both start at zero, and $D^+ u = dot(epsilon)^* <= D^+ v$ at every instant by step 2, so in particular wherever $u > v$. Lemma 1 gives $dot(epsilon)^* t <= c_2 (t)$. With $u = c_1 (t)$ and $v = dot(epsilon)^* t$ it gives $c_1 (t) <= dot(epsilon)^* t$. These are the two outer inequalities of Eq. (6). This is how the Lean proof does it. An engineer would integrate the rate inequality, and the lemma is the form of that step that works with right derivatives and creep laws that need not be continuous.

*Step 4: the identity (algebra).* Eq. (3), solved for the difference of the creep strains, reads

::: equation
c_2 (t) - c_1 (t) = Z / E_2 (sigma_2 (0) - sigma_2 (t)) = a(t)
:::

This is an equation, not a bound: at every instant the creep strains of the two bars differ by exactly the elastic follow-up strain of the stress change so far.

*Step 5: the inner inequalities (substitution).* From step 4, $c_2 = c_1 + a(t)$, and $c_1 <= dot(epsilon)^* t$ from step 3, so $c_2 (t) <= dot(epsilon)^* t + a(t)$. In the same way $c_1 = c_2 - a(t) >= dot(epsilon)^* t - a(t)$. Each outer inequality has become the inner inequality of the other bar.

*Step 6: the allowance.* By step 1, $sigma_2 (t) >= sigma_2^*$, so $a(t) <= a^*$.

### Check it with numbers

Take the case of the paper's Fig. 2: the 7.7 % layer at a mean stress of 240 MPa, equal moduli of 146 000 MPa, loaded plastically with a tensile ratio of 2.73, and a creep strength ratio of 1.75. The layer starts the dwell at 578 MPa and its steady-state stress is 398 MPa. With $Z = 1.08$,

::: equation
a^* = 1.08 times (578 - 398) / (146 thin 000) = 0.13 thin %
:::

The layer has 180 MPa to shed, which is about 0.12 % of elastic strain, and the follow-up factor adds the rest. The solver's creep strains stay inside this band (right panel of the figure in Section 6). The bound also gives the time for the layer to reach a creep strain $epsilon$ without any integration. From $dot(epsilon)^* t <= c_2 <= dot(epsilon)^* t + a^*$, that time lies between $1 - a^* \/ epsilon$ and 1 times the steady-state estimate $epsilon \/ dot(epsilon)^*$. For 0.5 % creep strain, and the allowance before rounding, the lower figure is 0.73. The solver gives 0.75.

### What each hypothesis does

- *$sigma_2 (0) >= sigma_2^*$* fixes which bar is called bar 2. If the layer starts below its steady-state stress, as it does after elastic loading in these specimens, the bulk is bar 2 and the layer's creep strain lags the steady-state line by at most the allowance. The allowance is the same number whichever bar it is computed for, and the paper's tables quote it for the layer with its sign: positive when the layer sheds stress.
- *Non-decreasing creep laws* are used three times: to make $h$ non-decreasing in step 1 and for each rate inequality in step 2. With a rate that falls with stress none of these steps holds.
- *Creep rate a function of stress alone* is what lets step 2 compare rates by comparing stresses. With primary creep step 4 still holds, since it is equilibrium and compatibility, but steps 1 to 3 do not.
- *Not needed:* Norton's law, equal exponents, the time the redistribution takes, how far it has gone, or the creep law of either bar beyond the steady-state stress it implies. The allowance is an elastic quantity.

### Limits

The bound is only as good as its two inputs. $sigma_2^*$ needs both creep laws. $sigma_2 (0)$ needs the plasticity of loading, which the paper treats through one ratio (Section 9 of this guide). The theorem is for two uniform bars under uniaxial stress and a constant load.

## Theorem 9: any number of bars

### Statement

For the bars of Eq. (2) let $sigma_i^*$ be steady-state stresses for the load, with common rate $dot(epsilon)^*$. Measure the start of each bar by its elastic over-strain $q_i = (sigma_i (0) - sigma_i^*) \/ E_i$ and let $q_"max"$ and $q_"min"$ be the largest and smallest. If every creep law is non-decreasing, then for every bar and every instant (the paper's Eqs. (7) and (8))

::: equation
q_i - q_"max" <= c_i (t) - dot(epsilon)^* t <= q_i - q_"min"
:::

::: equation
-q_"max" <= epsilon(t) - epsilon(0) - dot(epsilon)^* t <= -q_"min", quad abs(sigma_i (t) - sigma_i^*) <= E_i (q_"max" - q_"min")
:::

### Proof, step by step

For three or more bars the model does not reduce to one equation, and the stresses need not move one way, so the proof of Theorem 8 is not available. The proof works with the bar that is furthest out at each instant.

*Step 0: the signs of $q_"max"$ and $q_"min"$.* The start stresses and the steady-state stresses carry the same load, so $sum_i phi_i (sigma_i (0) - sigma_i^*) = 0$, that is $sum_i phi_i E_i q_i = 0$. A sum of the $q_i$ with positive weights is zero, so they cannot all be positive or all negative: $q_"max" >= 0 >= q_"min"$. The same argument at any later instant shows that the over-strains $(sigma_i (t) - sigma_i^*) \/ E_i$ always include one that is not negative and one that is not positive.

*Step 1: an identity (algebra).* Write the first of Eq. (2) at time $t$ and at time 0 and subtract. The mismatch strain cancels and $c_i (0) = 0$:

::: equation
(sigma_i (t) - sigma_i (0)) / E_i + c_i (t) = epsilon(t) - epsilon(0)
:::

Add $q_i$ to both sides and move $c_i$ across:

::: equation
(sigma_i (t) - sigma_i^*) / E_i = h_i (t) + epsilon(t) - epsilon(0) - dot(epsilon)^* t, quad h_i (t) = q_i - c_i (t) + dot(epsilon)^* t
:::

The last three terms on the right are the same for every bar. So the over-strain of a bar at time $t$ is its own $h_i (t)$ plus something common to all bars. (This $h_i$ is a function of time and has nothing to do with the $h(s)$ of Eq. (4). The paper uses the letter for both.)

*Step 2: the largest $h_i$ does not rise (non-decreasing creep law).* By step 1 the bar with the largest $h_i$ at an instant is the bar with the largest over-strain at that instant, and by step 0 that over-strain is not negative. So this bar is at or above its steady-state stress, it creeps at least as fast as $dot(epsilon)^*$, and $D^+ h_i = dot(epsilon)^* - f_i (sigma_i) <= 0$.

*Step 3: so no $h_i$ ever exceeds $q_"max"$ (a fence, as in Section 3.3).* At the start $h_i (0) = q_i <= q_"max"$. The claim is that a finite family of functions stays at or below its largest start value if, at every instant, whichever member is largest is not rising. The Lean proof uses the fence $q_"max" + delta (1 + t)$ for a small $delta > 0$. Every $h_i$ starts strictly below it. If one of them touched it first, that one would be the largest at that instant, so by step 2 not rising, while the fence rises: it cannot get past. So every $h_i$ stays below every such fence, and letting $delta$ shrink gives $h_i (t) <= q_"max"$.

*Step 4: the other side.* The bar with the smallest $h_i$ has the smallest over-strain, which is not positive. It is at or below its steady-state stress, creeps at most as fast as $dot(epsilon)^*$, and its $h_i$ does not fall. So $h_i (t) >= q_"min"$. Writing out $q_"min" <= q_i - c_i (t) + dot(epsilon)^* t <= q_"max"$ and rearranging gives Eq. (7).

*Step 5: the total strain.* Call the common term $g(t) = epsilon(t) - epsilon(0) - dot(epsilon)^* t$. By step 1, $g(t)$ is the over-strain of bar $i$ minus $h_i (t)$, for any bar. Choose a bar whose over-strain at time $t$ is not negative: $g(t) >= - h_i (t) >= - q_"max"$. Choose one whose over-strain is not positive: $g(t) <= - h_i (t) <= - q_"min"$.

*Step 6: the stresses.* The over-strain of bar $i$ is $h_i (t) + g(t)$, with $h_i$ between $q_"min"$ and $q_"max"$ and $g$ between $-q_"max"$ and $-q_"min"$. The sum lies between $-(q_"max" - q_"min")$ and $q_"max" - q_"min"$.

### Check it with numbers

*Two bars.* In the case of Section 4.3 the bulk starts at 212 MPa against a steady 227 MPa, so $q_1 = -0.01 thin %$, and the layer has $q_2 = 0.12 thin %$. The spread is 0.13 %, which is $a^*$. The paper notes that for two bars $q_"max" - q_"min"$ is exactly $a^*$, checked by computer algebra, so Theorem 9 is Theorem 8 carried to any number of bars, with $a^*$ in place of the sharper $a(t)$.

*A graded layer.* The paper integrates a section of 12 rings and a core at 240 MPa, with creep strength following an assumed hardness profile and the tensile ratio at the surface raised to 2.73 so that there is a transient at all. The surface slice starts at 559 MPa against a steady 488 MPa. The spread of the over-strains is 0.051 % strain, and the largest departure of any creep strain from the steady-state line in the solver is 0.048 %. In the same run the stress of three slices in the middle of the layer went beyond both its first and its last value, by up to 0.1 MPa. That is small, but it shows that one-way movement of the stresses is a property of two bars and that this theorem could not have been proved the way Theorem 8 was.

### Hypotheses and limits

Non-decreasing creep laws are used in steps 2 and 4. The existence of a steady state for the load is assumed. The theorem does not show that the steady state is approached. The bars are finite in number, so nothing is claimed for a continuous profile. As said in Section 1, this bound was not searched for separately in the literature.

## Theorem 10: the single-point equation as a bound

### Statement

Part I studied one material point relaxing with a follow-up factor towards the stress that a primary load sustains. Write that equation for bar 2 alone, with the target stress $sigma_2^*$ and the factor $Z$ of Proposition 2 (the paper's Eq. (9)):

::: equation
D^+ sigma_R = - E_2 / Z (f_2 (sigma_R) - f_2 (sigma_2^*)), quad sigma_R (0) = sigma_2 (0)
:::

If $sigma_2 (0) >= sigma_2^*$ then $sigma_2 (t) <= sigma_R (t)$ throughout the dwell, whatever the creep law of bar 1, and for any $g$ that is non-decreasing in stress between $sigma_2^*$ and $sigma_2 (0)$ (the paper's Eq. (10))

::: equation
g(sigma_2^*) thin T <= integral_0^T g(sigma_2) dif t <= integral_0^T g(sigma_R) dif t
:::

### Proof, step by step

*Step 1: set up the comparison (Lemma 1).* Take $u = sigma_2$, the true stress of bar 2, and $v = sigma_R$. They start equal. It remains to compare their rates at an instant at which $sigma_2 > sigma_R$.

*Step 2: the rates at such an instant.* The true stress obeys Eq. (4), $D^+ sigma_2 = - (E_2 \/ Z) (f_2 (sigma_2) - f_1 (sigma_1))$. Two facts bound the bracket from below. Since $sigma_2 > sigma_R$ and $f_2$ is non-decreasing, $f_2 (sigma_2) >= f_2 (sigma_R)$. Since $sigma_1 <= sigma_1^*$ by Theorem 3 and $f_1$ is non-decreasing, $f_1 (sigma_1) <= f_1 (sigma_1^*)$, and $f_1 (sigma_1^*) = f_2 (sigma_2^*)$ because that is what a steady state is. Together

::: equation
f_2 (sigma_2) - f_1 (sigma_1) >= f_2 (sigma_R) - f_2 (sigma_2^*)
:::

Multiplying by $- E_2 \/ Z$, which is negative, reverses the inequality: $D^+ sigma_2 <= D^+ sigma_R$.

*Step 3: conclude.* Lemma 1 gives $sigma_2 (t) <= sigma_R (t)$ on the whole dwell.

*Step 4: the integrals.* The single-point stress itself stays between its target and its start, by the barrier argument of Section 3.4 applied to Eq. (9). So $sigma_2^* <= sigma_2 (t) <= sigma_R (t) <= sigma_2 (0)$ at every instant. Apply the non-decreasing function $g$ to the first three, which keeps the order, and integrate over the dwell, which also keeps it. With $g = f_2$ the middle integral is the creep strain of bar 2. With $g$ a damage rate it is the damage.

The physical content of step 2 is that the partner helps. In the two-bar structure bar 1 creeps more slowly than its steady rate while it is gaining stress, so the difference of the rates, which drives the relaxation of bar 2, is larger than the single-point equation assumes. The true stress relaxes at least as fast.

### Check it with numbers

For the case of Section 4.3 the solution of Eq. (9) lies above the two-bar stress by at most 2.1 MPa, in a relaxation from 578 to 398 MPa. With these two inputs the single-point equation is there almost exact. The left panel of the figure shows it.

::: figure redistribution
Figure 2 of the paper: the 7.7 % layer loaded plastically to 240 MPa, with a tensile ratio of 2.73 and a creep strength ratio of 1.75. Left: stress in each bar over the applied stress, with the single-point bound of Eq. (9) on the layer and the steady states, on a logarithmic time axis. Right: creep strain of each bar beyond the steady-state line, with the redistribution allowance shaded.
:::

### What each hypothesis does

- *The target is $sigma_2^*$,* the steady-state stress of the two-material structure. It is not the stress from the primary load in a homogeneous analysis, which here would be 240 MPa. A target below $sigma_2^*$ would let the single-point stress relax below $sigma_2^*$, where the true stress never goes, and the bound would be lost.
- *The follow-up factor is the elastic $Z$ of the two bars.* Step 2 compares two right-hand sides with the same factor $E_2 \/ Z$ in front. Neither input is the usual one for the single-point equation.
- *Bar 2 is the bar that sheds stress.* For the bar that gains stress nothing of the kind holds. Its creep strain is bounded by the steady-state line instead (Theorem 8).
- *$g$ non-decreasing between $sigma_2^*$ and $sigma_2 (0)$.* A creep rate qualifies. A ductility-exhaustion damage rate qualifies when it does not fall with stress over that range.
- *The creep law of bar 1* is needed only to find $sigma_2^*$.

## Theorem 11 and Proposition 12: a uniform layer for a graded one

### Statement

Under Norton creep with one exponent in every bar, let $L$ be the slices of the layer, $Phi$ their total share, and a bar over a symbol the area mean over the layer (the paper's Eq. (11)):

::: equation
overline(kappa) = 1 / Phi sum_(i in L) phi_i kappa_i, quad A_"eq" = overline(kappa)^(-n), quad Phi = sum_(i in L) phi_i
:::

Replace the slices by one bar with share $Phi$ and coefficient $A_"eq"$. Then (i) the steady-state stress of every other bar, the creep rate and the load carried by the layer are unchanged, and (ii) the steady-state stress of slice $i$ is $kappa_i \/ overline(kappa)$ times the stress of the uniform layer. Proposition 12 adds (the paper's Eq. (12))

::: equation
(overline(A))^(-1\/n) <= overline(kappa) <= (overline(1\/A))^(1\/n)
:::

the first inequality for every $n > 0$ and the second for every $n >= 1$.

### Proof, step by step

*Theorem 11(i), by substitution.* In Eq. (5) the layer appears only through the sum $S = sum_j phi_j kappa_j$, and its part of that sum is $sum_(i in L) phi_i kappa_i = Phi overline(kappa)$. A single bar with share $Phi$ and strength $overline(kappa)$ contributes $Phi overline(kappa)$ as well, and its coefficient is $overline(kappa)^(-n) = A_"eq"$. So $S$ is unchanged, and with it $dot(epsilon)^* = (P \/ S)^n$ and every $sigma_j^* = P kappa_j \/ S$ outside the layer. The load carried by the slices is $sum_(i in L) phi_i sigma_i^* = P Phi overline(kappa) \/ S$, which is the share $Phi$ times the stress $P overline(kappa) \/ S$ of the uniform layer.

*Theorem 11(ii).* In the steady state every stress is $P \/ S$ times the strength of its bar. Dividing the stress of slice $i$ by that of the uniform layer leaves $kappa_i \/ overline(kappa)$. A mean cannot exceed its largest member, so the strongest slice is at or above the uniform layer's stress.

*Proposition 12, first inequality (Jensen).* The function $g(x) = x^(-1\/n)$ is convex for $x > 0$ and any $n > 0$: its second derivative is $(1\/n)(1\/n + 1) x^(-1\/n - 2)$, which is positive. Apply Jensen's inequality with the weights $phi_i \/ Phi$ and the points $A_i$. The mean of $g(A_i) = kappa_i$ is at least $g$ of the mean of $A_i$, which is the first inequality. The Lean proof reaches the same inequality from the concavity of the logarithm and the convexity of the exponential.

*Proposition 12, second inequality (power mean).* For $n >= 1$ the function $x^n$ is convex, so the mean of $kappa_i^n$ is at least the $n$-th power of the mean of $kappa_i$. Since $kappa_i^n = 1 \/ A_i$, that reads $overline(1\/A) >= overline(kappa)^n$, and the $n$-th root is the second inequality. For $n < 1$ the function $x^n$ is concave and this step is not available, which is why the statement asks for $n >= 1$.

In words: a uniform layer with the mean creep coefficient is never stronger than the equivalent layer, because that mean is dominated by the weakest slices. A uniform layer with the mean reduction of the creep rate, which is a mean of $1 \/ A$, is never weaker, because that mean is dominated by the strongest.

### Check it with numbers

Under the hypothesis that creep strength follows hardness (Section 8 of this guide), the paper's Table 6 gives for the heavier treatment of the High Mn cast, over three assumed profile shapes:

| Uniform layer by | Creep-rate ratio, bulk over layer | Reduction of the specimen's creep rate |
|---|---|---|
| mean creep coefficient | 26 to 50 | 1.44 to 1.46 |
| mean strength (the equivalent layer) | 100 to 270 | 1.68 to 1.78, the graded value |
| mean rate reduction | 420 to 760 | 2.01 to 2.05 |

One layer has three "average" creep-rate ratios that differ by a factor of 15 to 18 between the lowest and the highest, and only the middle one reproduces the creep rate of the specimen. What the uniform layer loses is the stress inside the layer: at the surface the steady-state stress is 1.32 to 1.45 times that of the equivalent uniform layer for the heavier treatment and 1.23 to 1.31 times for the lighter one.

### Hypotheses and limits

Everything here is for the steady state and for one exponent in every slice. With exponents that differ, no single uniform layer is equivalent at every load. By Theorem 9 the creep strains of any two slices differ by at most twice the spread of the over-strains at the start, however the layer is graded, so where a strain-based damage calculation with a uniform layer differs from one with the graded layer it is through the local stress and the local ductility.

## Reading the published tests

### The formula and its inverse

The tests are creep tests at 550 °C on solid specimens of 7 mm diameter, as received and after pre-carburisation. The reading uses only Proposition 5(i), which is classical. A homogeneous bar creeps at $A_1 P^n$. The two-bar specimen creeps in the steady state at $A_1 (sigma_1^*)^n$ with $sigma_1^* = P \/ (phi_1 + phi_2 rho)$. The reduction of the creep rate by the layer is the ratio, and it can be solved for the strength ratio that a measured reduction needs. Writing $R$ for the reduction, which is this guide's letter and not the paper's:

::: equation
R = (phi_1 + phi_2 rho)^n, quad rho = (R^(1\/n) - phi_1) / phi_2
:::

The reduction does not depend on the test stress. The exponent, $n = 9.82$ from a fit to the 12 as-received rates of the same cast, is what makes a thin layer visible at all: the bracket is the area mean of the strength relative to the bulk, and a mean only 6 % above the bulk lowers the creep rate by 1.8. Nothing is fitted to the carburised tests.

### Check it with numbers

The first test on the deeper layer has $R = 1.74$ and $phi_2 = 0.077$. Then $R^(1\/n) = 1.058$ and $rho = (1.058 - 0.923) \/ 0.077 = 1.75$. The layer stress is $rho$ times the bulk's: $1.75 times 200 \/ 1.058 = 331$ MPa.

The other tests on the deeper layer are worked the same way and need 1.80, 2.06, 2.27 and 1.96 at 220, 240, 275 and 296 MPa, with layer stresses of 372 to 568 MPa (the paper's Table 1).

*The deeper layer.* A strength ratio of 1.75 to 2.27 is a creep-rate ratio $rho^n$ of 250 to 3100 at one stress. Three other published numbers for this layer are of the size of $rho$: peak hardness 2.32 times the bulk, 0.2 % proof stress 516 MPa against 189 MPa (a ratio of 2.73), and the proof stress of the carburised specimens, which implies a layer about 2.3 times stronger in tension if the bulk is unchanged.

*The earlier value.* The creep-rate ratio of 22 quoted in the thesis is a strength ratio of 1.35 with that test's exponent. Then $R = (0.923 + 0.077 times 1.35)^n = 1.30$, inside the scatter of the as-received tests about their fit, which is 0.73 to 1.4. It does not account for measured reductions of 1.7 to 2.5.

*A layer held at its proof stress.* If the layer simply carried 516 MPa, the bulk stress would be $(P - phi_2 times 516) \/ phi_1$ and the reduction would fall with test stress from 4.0 at 200 MPa to 1.9 at 296 MPa. The measured reductions show no such fall.

*The shallow layer.* One test, $R = 2.82$ with a layer of 1.9 % of the section, needs $rho = 6.75$ and a layer stress of about 1460 MPa, 2.8 times the proof stress quoted for the layer. With the layer at that proof stress the reduction would be 1.25. The paper concludes that load shedding to a layer of the measured depth cannot explain this test, and that it is one test.

::: figure published_tests
Figure 1 of the paper. Reduction of the minimum creep rate by pre-carburisation against test stress: the published tests, a uniform layer with the earlier creep-rate ratio, the reduction the deeper layer would give if held at its proof stress, and the graded layer of the hardness hypothesis. The band is the scatter of the as-received tests about their fit.
:::

### Assumptions in the reading

The minimum creep rate of a test is taken to be the steady-state rate of the model. The support for that is from the solver: in all 36 cases run, the lowest rate of the total strain over the dwell is within 4 % of the steady-state rate. The rate of the total strain is the stiffness-weighted mean of the two creep rates, which follows from differentiating equilibrium with $sigma_i = E_i (epsilon - c_i - m_i)$:

::: equation
D^+ epsilon = (phi_1 E_1 f_1 (sigma_1) + phi_2 E_2 f_2 (sigma_2)) / (phi_1 E_1 + phi_2 E_2)
:::

A residual stress in the layer is a mismatch strain. It changes the start of the dwell and not the steady state, so in this model it cannot change the minimum creep rate. The oxide and the metal it consumed are ignored.

### The hardness hypothesis

If the stress for a given creep rate is proportional to the local hardness, there is no free number, and by Proposition 7 the reduction is the $n$-th power of the area mean of the hardness ratio. The profile between the two published hardness values was not available, so three shapes are tried. This gives 1.68 to 1.78 against 1.74 to 2.50 measured for the heavier treatment of the High Mn cast, 1.12 against 2.82 for the shallow layer, and 1.7 to 1.8 against about 8 for the Low Mn cast (a weak comparison: one as-received test and a borrowed exponent). The power of the hardness ratio that would match is near one, above two and about four. The paper concludes that no single relation between hardness and creep strength fits the three conditions.

## The thin-layer allowance

### Statement

All the test stresses exceed the proof stress of the bulk, so the start of the dwell is set by plasticity. The paper carries that through one number, the tensile ratio: the stress of the layer over that of the bulk when loading ends. The paper writes it $tau$, the same letter it uses for the time constant in Proposition 5. Then (the paper's Eq. (13))

::: equation
sigma_1 (0) = P / (phi_1 + phi_2 tau), quad sigma_1^* = P / (phi_1 + phi_2 rho), quad a^* approx P / E_2 (tau - rho)
:::

with the layer at $tau$ and $rho$ times these.

### Derivation

The start and the steady state have the same form because each is "a stress ratio plus equilibrium": $sigma_2 = tau sigma_1$ or $sigma_2 = rho sigma_1$, put into $phi_1 sigma_1 + phi_2 sigma_2 = P$. Insert both layer stresses into the allowance of Theorem 8 and put the difference over a common denominator. This intermediate line is not printed in the paper and was checked with computer algebra for this guide:

::: equation
a^* = (Z P) / E_2 (tau / (phi_1 + phi_2 tau) - rho / (phi_1 + phi_2 rho)) = (Z P) / E_2 thin (phi_1 (tau - rho)) / ((phi_1 + phi_2 tau) (phi_1 + phi_2 rho))
:::

For a thin layer $phi_2 -> 0$, so $phi_1 -> 1$, $Z -> 1$ and both brackets in the denominator tend to one. What is left is $P (tau - rho) \/ E_2$.

The sign is the finding. The layer sheds stress if it is stronger in tension than in creep, relative to the bulk, and gains stress if it is stronger in creep. The size is the elastic strain of the mean stress times the difference of two ratios.

### Check it with numbers

At 240 MPa the elastic strain $P \/ E_2$ is 0.16 %. The paper's Table 4 for the 7.7 % layer:

| Tensile ratio | Creep strength ratio | Exact allowance (%) | Thin-layer estimate (%) |
|---|---|---|---|
| 2.00 | 1.35 | 0.10 | 0.11 |
| 2.00 | 1.75 | 0.04 | 0.04 |
| 2.00 | 2.27 | -0.04 | -0.04 |
| 2.73 | 1.35 | 0.19 | 0.23 |
| 2.73 | 1.75 | 0.13 | 0.16 |
| 2.73 | 2.27 | 0.06 | 0.08 |

The estimate is larger in size than the exact value for the 7.7 % layer, by the factor in the exact line above, and for the 1.9 % layer it is within 0.01 % strain of the exact allowance. For the published specimens the tensile ratio lies between about 2.0 and 2.73 and the creep strength ratio between 1.75 and 2.27, so the difference can have either sign. Over all stresses and both layers the over-strain of the layer runs from -0.05 to 0.19 % strain, and the layer reaches 0.5 % creep strain at 0.63 to 1.1 of the steady-state time. After elastic loading the layer starts at 0.48 to 0.77 of its steady-state stress and lags by no more than 0.19 %.

### Limits

The tensile curve of the layer is not published, so the tensile ratio is bracketed, not measured: 2.73 is the ratio of the two proof stresses and 2.3 is implied by the proof stress of the carburised specimens. The paper's statement is that the transient in these specimens is bounded but not determined, and that its sign awaits a tensile curve and a creep rate measured on the same layer material.

## Supporting results

These are the paper's Lemma 1 to Proposition 7. The paper calls them known, or a few lines from the model, and proves them in its Appendix A.

**Lemma 1 (comparison principle).** Section 3.3. Proved in Part I by the fence argument.

**Proposition 2 (one relaxation equation).** Eqs. (3) and (4). Idea of the proof: eliminate $sigma_1$ and collect $sigma_2$, as in Section 2.2.

**Theorem 3 (the stresses move one way).** Parts (i) and (iii) are in Section 3.4. (ii) If $sigma_2 (0) >= sigma_2^*$, the dwell has no end and $f_2$ is strictly increasing, then $sigma_2 (t) -> sigma_2^*$. Idea for (ii): a stress that never rises and is bounded below has a limit $L >= sigma_2^*$. If $L$ were above $sigma_2^*$ then $h(sigma_2) >= h(L) > 0$ for all time, the stress would fall at a rate bounded away from zero for ever, and it would pass below $L$. So $L = sigma_2^*$. Strictness is what makes $h(L) > 0$.

**Proposition 4 (a partner that creeps faster).** If two structures differ only in the creep law of bar 1, and the second partner creeps at least as fast at every stress, then bar 2 carries at least as much stress in the second structure at every instant. Idea: Lemma 1 with the two stress histories of bar 2 as $u$ and $v$. Where the first is above the second, its partner is at a lower stress and has the slower law, so its $h$ is larger and it relaxes at least as fast.

**Proposition 5 (Norton creep).** (i) $sigma_1^* = P \/ (phi_1 + phi_2 rho)$ and $sigma_2^* = rho sigma_1^*$. (ii) After elastic loading bar 2 starts at or above its steady-state stress if and only if $rho <= E_2 \/ E_1$. (iii) Close to the steady state the stresses approach it as $e^(-t\/tau)$ with $dot(epsilon)^* tau = (phi_1 \/ E_2 + phi_2 \/ E_1) thin sigma_1^* sigma_2^* \/ (n P)$. Idea: (i) equal rates give $sigma_2 = rho sigma_1$. (ii) elastic loading gives a stress ratio $E_2 \/ E_1$ and the steady state gives $rho$, under the same equilibrium equation, so the larger ratio puts more stress in bar 2. (iii) replace $h$ by its tangent at $sigma_2^*$, where $h'(sigma_2^*) = n dot(epsilon)^* P \/ (phi_1 sigma_1^* sigma_2^*)$, which turns Eq. (4) into a linear equation with time constant $tau = Z \/ (E_2 h'(sigma_2^*))$. Part (iii) is computer algebra and solver, not Lean. For the specimens the time constant is 81 to 6 200 hours, and by Theorem 8 it does not enter the bound on creep strain.

**Proposition 6 (displacement control).** With $P = 0$, Norton creep with one exponent $n > 1$ and bar 2 starting in tension: (i) $sigma_2 (t) = (sigma_2 (0)^(1-n) + (n-1) E_2 A_"eff" t \/ Z)^(-1\/(n-1))$ with $A_"eff" = A_2 + A_1 (phi_2 \/ phi_1)^n$. (ii) With a ductility $epsilon_f = C dot(epsilon)^(n_1) sigma^(-m_1)$ in bar 2, its damage is $(A_2 \/ A_"eff")^(1 - n_1)$ times that of the single point with coefficient $A_"eff"$. (iii) If $n (1 - n_1) + m_1 > 0$ that damage falls as $A_1$ rises. Idea: with no load $sigma_1 = - (phi_2 \/ phi_1) sigma_2$, and the odd extension of Norton's law gives $h(s) = A_"eff" s^n$, whose relaxation has a closed form. Part (iii) is by hand with computer algebra and solver, not Lean.

**Proposition 7 (Norton creep in many bars).** Eq. (5). By substitution.

## Evidence, limits and notation

### What kind of evidence is behind each claim

| Claim | Evidence |
|---|---|
| Lemma 1. Proposition 2, Theorem 3, Proposition 4, Proposition 5(i) and (ii), Proposition 6(i) and (ii), Proposition 7 | Proved in Lean: Lemma 1 in Part I, the others here (R1, R2, S1, S5 to S7, N1 to N5, M4) |
| Proposition 5(iii), Proposition 6(iii) | Computer algebra, checked against the solver. Not in Lean |
| Theorems 8, 9 and 10. Theorem 11 with Proposition 12 | Proved in Lean (S2. M1 to M3. S3, S4. G1 to G4) |
| $q_"max" - q_"min" = a^*$ for two bars, and Eq. (13) | Computer algebra |
| The inequalities of Theorems 3, 8 and 10 in 36 cases and of Theorem 9 in one graded case. Lowest strain rate within 4 % of the steady rate | Solver: Eq. (1) integrated directly with LSODA, without the reduction, and Eq. (2) for the graded case, with the inequalities asserted at every stored instant |
| Strength ratios of 1.75 to 2.27, and everything in Sections 8 and 9 that carries a unit | Read from one published paper: six creep tests on carburised specimens of one cast, two on a second cast, two hardness values per condition |

The proofs printed in the paper, and the steps in this guide, are accounts for a reader. What was machine-checked is the Lean text.

### What the paper does not show

- It does not show that the model describes a carburised specimen. The bars are uniaxial, loading is monotonic, and primary creep, tertiary creep, oxidation and cracking of the layer are left out. The published tests report cracks in the layer by 0.5 % creep strain, after which the layer no longer carries its share.
- It does not determine the transient in the published specimens. The sign of $tau - rho$ is open.
- It does not explain the test on the shallow layer or the two tests on the Low Mn cast, and it does not establish a relation between hardness and creep strength. The hardness profiles are assumed.
- It does not prove that a solution of the model exists, that the steady state is approached for many bars, or anything for a continuous profile.
- It does not establish novelty beyond "not found". Earlier work on the time and strain of redistribution, by Calladine and by Ainsworth, and the classical bounding theorems are known to the work only from secondary descriptions or by name. It proposes no change to any assessment procedure.

### Notation

| Symbol | Meaning |
|---|---|
| $E_i$, $phi_i$ | Young's modulus of bar $i$ and its share of the cross-section |
| $sigma_i (t)$, $c_i (t)$ | Stress and creep strain of bar $i$ in the dwell |
| $f_i$ | Creep law of bar $i$: creep strain rate as a function of stress |
| $P$, $T$, $D^+$ | Mean stress on the section. Length of the dwell. Right derivative in time |
| $m$, $m_i$ | Mismatch strain at the start of the dwell |
| $Z$ | Elastic follow-up factor of bar 2, $1 + (phi_2 E_2) \/ (phi_1 E_1)$ |
| $h(s)$ | $f_2 (s) - f_1 ((P - phi_2 s) \/ phi_1)$, the redistribution law |
| $sigma_i^*$, $dot(epsilon)^*$ | Steady-state stress of bar $i$ and the common steady-state creep rate |
| $a(t)$, $a^*$ | $Z (sigma_2 (0) - sigma_2 (t)) \/ E_2$ and its largest value, the redistribution allowance |
| $epsilon(t)$, $q_i$ | Total strain common to the bars. Elastic over-strain $(sigma_i (0) - sigma_i^*) \/ E_i$, with extremes $q_"max"$ and $q_"min"$ |
| $A_i$, $n$ | Norton coefficient and exponent |
| $kappa_i$, $overline(kappa)$ | Creep strength $A_i^(-1\/n)$ and its area mean over the layer |
| $rho$ | Creep strength ratio, layer over bulk, $(A_1 \/ A_2)^(1\/n)$ |
| $tau$ | Tensile ratio in Section 9 of this guide. Time constant in Proposition 5 |
| $A_"eq"$, $A_"eff"$ | Coefficient of the equivalent uniform layer. Effective coefficient under displacement control |
| $Phi$, $L$ | Total share of the layer and the set of its slices |
