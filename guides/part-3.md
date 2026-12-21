title: A reader's guide to Part III
subtitle: Creep damage through a carburised layer: the mathematics, step by step
date: Guide, 19 December 2026
byline: A companion to the paper by **Janis Cakstins**
status: A guide to Part III of *Machine-checked creep mechanics*, for a reader who knows creep but has not worked with proofs. It adds no results: it states each result of the paper and walks through its proof. Written by Claude, an AI model made by Anthropic, at the author's request. Where the two differ, the paper is right.
---

## What the paper claims, and on what kind of evidence

Part III has four findings and a check. They rest on different kinds of evidence, and the paper is careful to say which. The table keeps them apart; the rest of this guide goes through each in turn.

| Claim | Where | Kind of evidence |
|---|---|---|
| The creep strain of every slice of the section equals the creep strain the specimen records, corrected by the slice's start over-strain $q_i$, to within the allowance $a$ | Propositions 1 and 2, Eqs. (4), (5) | Proved, and checked in Lean (D1, D2) |
| With rate-independent ductilities, slices reach unit damage in the order of their ductilities, whatever their creep strengths | Proposition 3 | Proved, and checked in Lean (D3) |
| In 23 sectioned tests, crack depth follows creep strain and hardly creep rate | Section 3, Table 2 | Analysis of published data |
| The cracking read through Proposition 2 gives an effective ductility rising from about zero at the surface to 1.36 to 1.44 % at the carburised depth | Section 3, Table 1 | Published data read through a proved statement, with three stated caveats |
| A uniform layer of the mean strength understates the surface damage rate by $(kappa_i \/ overline(kappa))^(m_1)$, which is 2.5 to 5.0 | Proposition 4, Section 4 | Formula proved (D4, D5); the size needs a published ductility law and the assumption that creep strength follows hardness |
| A layer that hardens under load ends with less creep strain than the section, by at most $P(rho - 1)(1 - phi) \/ (E(1 + phi(rho - 1)))$ | Corollary 7, Eq. (8) | Identity proved; the condition it needs is proved for a layer hardened at once and observed in the solver otherwise |
| Radial and hoop stress in a round bar vanish in the steady state and change the surface damage by a few per cent before it | Propositions 5 and 6, Section 6 | Steady state proved (T1 to T4); sizes from a solver |

::: note The concepts behind this
This guide assumes ductility exhaustion, the stress-modified ductility, Spindler's multiaxial factor and the two-bar picture of a carburised section. If any of those has faded, the companion *Background* guide in this folder goes through them in textbook order with the literature.
:::

## The model in equations

A section is cut into slices that are stretched together: bars in parallel. Slice $i$ has modulus $E_i$, share $phi_i$ of the area, stress $sigma_i (t)$, creep strain $c_i (t)$ accumulated in the dwell, and a creep law $f_i$ giving creep rate from stress. The whole model is the paper's Eq. (1):

::: equation
sum_i phi_i sigma_i = P, quad (sigma_i) / (E_i) + c_i + m_i = epsilon, quad D^+ c_i = f_i (sigma_i), quad c_i (0) = 0
:::

Read from left to right:

1. **Equilibrium.** The slices carry the mean stress $P$ between them. $P$ is constant: the test is load-controlled.
2. **Compatibility.** Every slice has the same total strain $epsilon(t)$, made up of its elastic strain, its creep strain and a *mismatch strain* $m_i$ that does not change during the dwell. The mismatch is whatever else the slice carried when the dwell began: plastic strain from loading, thermal strain. Only differences between the $m_i$ matter, because a common part can be absorbed into $epsilon$.
3. **Creep.** Each slice creeps at the rate its own law gives at its own stress. $D^+$ is a right derivative (Section 3.1).
4. **Start.** Creep strain is counted from the start of the dwell.

What a creep test records is $epsilon(t) - epsilon(0)$: the extensometer cannot tell slices apart.

A **steady state** is a set of stresses $sigma_i^*$ that carry the load, $sum_i phi_i sigma_i^* = P$, and at which all slices creep at one rate, $f_i (sigma_i^*) = dot(epsilon)^*$ for every $i$. For Norton creep $f_i (sigma) = A_i sigma^n$ with one exponent, write the creep strength of a slice as $kappa_i = A_i^(-1\/n)$, so that $f_i (sigma) = (sigma \/ kappa_i)^n$. Equal rates then mean equal $sigma_i \/ kappa_i$, so

::: equation
sigma_i^* = r kappa_i, quad r = P / (sum_j phi_j kappa_j), quad dot(epsilon)^* = r^n
:::

The number $r$ is the stress a slice of unit strength would carry. The Lean files call it the reference stress; it is not a limit-load reference stress.

Part II measures how far the start of the dwell is from the steady state by the **elastic over-strain** of each slice, and calls the spread of the over-strains the **allowance** (the paper's Eq. (2)):

::: equation
q_i = (sigma_i (0) - sigma_i^*) / (E_i), quad a = q_"max" - q_"min"
:::

Both are elastic strains, known once the loading is known. A slice with $q_i > 0$ starts over-stressed and has stress to shed. Part II's Theorem 9 then bounds everything that happens later (the paper's Eq. (3)):

::: equation
q_i - q_"max" <= c_i (t) - dot(epsilon)^* t <= q_i - q_"min", quad abs(sigma_i (t) - sigma_i^*) <= E_i a
:::

In words: the creep strain of every slice stays within a fixed band around the steady-state line $dot(epsilon)^* t$, and the width of the band is the allowance. Nothing about how long redistribution takes appears in it. Part III rests on this bound, so Section 4 below proves it in full.

## The mathematics the proofs use

Five ideas carry every proof in Part III. None is advanced, but none is part of an engineering course either.

### Right derivatives

$D^+ u(t)$ is the slope of $u$ looking forward in time only:

::: equation
D^+ u(t) = lim_(h -> 0^+) (u(t + h) - u(t)) / h
:::

For a smooth function it is the ordinary derivative. The papers use it for two reasons. A creep law with a kink (a change of mechanism, a shelf) gives a creep strain whose slope jumps, and a right derivative still exists there. And a proof about "what happens next" only ever needs the forward slope. Reading $D^+$ as $dif \/ dif t$ loses nothing.

### The only thing assumed about a creep law

Propositions 1 to 3 never use Norton's law. They assume one thing: each $f_i$ is **non-decreasing**, meaning $s <= s'$ implies $f_i (s) <= f_i (s')$. More stress never gives less creep rate. Norton's law, a sinh law and a law with shelves all qualify; so does a law with a flat stretch. The benefit is that those results hold for any such law, with any exponent in any slice. Proposition 4 is the first to need Norton's law, and it says so.

### An inequality from equilibrium

Both the actual stresses and the steady-state stresses carry the same load, so $sum_i phi_i (sigma_i (t) - sigma_i^*) = 0$ at every instant. Write each term as $phi_i E_i$ times the over-strain $(sigma_i (t) - sigma_i^*) \/ E_i$. The weights $phi_i E_i$ are positive, and a sum of positively weighted numbers can be zero only if the numbers are not all positive and not all negative. So at every instant:

- the slice with the **largest** current over-strain is at or above its steady-state stress;
- the slice with the **smallest** is at or below it.

At $t = 0$ this gives $q_"max" >= 0 >= q_"min"$. The same idea, in the form "a mean cannot exceed its largest member", proves part (ii) of Proposition 4.

### The largest member cannot rise

The central step of Part II's bound is this statement about a family of functions $h_1, ..., h_N$ of time:

> If, at every instant, whichever member is currently the largest has a right derivative that is not positive, then no member ever exceeds the largest starting value.

It sounds obvious and is slightly delicate, for two reasons: the identity of the largest member changes from instant to instant, and only forward slopes are known. The proof idea is worth seeing once, because every bound in this series is a variant of it.

Take any small $delta > 0$ and draw a *fence* that starts just above the largest starting value $M$ and rises slowly: $B(t) = M + delta(1 + t)$. Suppose some member got above the fence. Then there is a last instant $x$ up to which all members are at or below it. At $x$, some member touches the fence, and since all the others are at or below the fence it is the largest member. Its forward slope is at most zero, while the fence rises at slope $delta > 0$, so just after $x$ it is strictly below the fence again. Members not touching the fence at $x$ stay below it for a short while by continuity. So all members remain below the fence a little past $x$, which contradicts $x$ being the last such instant. Hence no member ever crosses, for any $delta$. Letting $delta$ shrink to zero leaves $h_i (t) <= M$.

This is a *comparison argument*: instead of solving the equations, show that a solution cannot cross a barrier, by looking at what would have to happen at the first crossing. The slowly rising fence is the standard device for turning "slope at most zero" into a strict inequality that can be contradicted. The Lean proof (`family_le_of_max_nonincreasing` in `Bars.lean`) is exactly this argument.

### A first-order linear equation

Proposition 5 solves $u' + u\/r = -e$ for $u(r)$, with $e$ constant. Multiply by $r$: the left side is $(r u)'$, so $(r u)' = -e r$, $r u = -e r^2 \/ 2 + C$ and

::: equation
u(r) = -(e r) / 2 + C / r
:::

The constant $C$ is fixed by a condition at the boundary of the domain. Here the domain includes the axis $r = 0$, where $C \/ r$ would be infinite, so $C = 0$. That one line is why a *solid* bar behaves differently from a tube, where the axis is not part of the body and $C$ survives (Part IV).

### How to read a Lean statement

Each result carries a label such as D2. Behind it is a statement in the Lean proof assistant, which a program has checked line by line against the axioms of mathematics. The check establishes that the conclusion follows from the hypotheses as written. It says nothing about whether the model fits a carburised bar. Here is D2, the statement behind Proposition 2, as it stands in the repository:

```lean
theorem bars_creepStrain_near_measured [Nonempty ι]
    (hE : ∀ i, 0 < E i) (hφ : ∀ i, 0 < φ i)
    (hf : ∀ i, Monotone (f i))
    (hs : ∑ i, φ i * s i = P) (hr : ∀ i, f i (s i) = r)
    (hlo : ∀ j, lo ≤ overStrain E s σ j)
    (hhi : ∀ j, overStrain E s σ j ≤ hi)
    (h : IsBars E φ f P m T ε σ c) :
    ∀ i, ∀ t ∈ Icc 0 T,
      |c i t - (ε t - ε 0) - overStrain E s σ i| ≤ hi - lo
```

Everything in round brackets before the colon is a hypothesis, with a name on the left and its content on the right. After the last colon comes the conclusion. Function application is written without brackets: `c i t` is $c_i (t)$.

| Lean | Meaning |
|---|---|
| `[Nonempty ι]` | there is at least one slice; `ι` is the set of slice labels |
| `hE : ∀ i, 0 < E i` | every modulus is positive |
| `hφ : ∀ i, 0 < φ i` | every area share is positive |
| `hf : ∀ i, Monotone (f i)` | every creep law is non-decreasing |
| `hs : ∑ i, φ i * s i = P` | the stresses `s i` carry the load: these are the $sigma_i^*$ |
| `hr : ∀ i, f i (s i) = r` | at them every slice creeps at one rate `r`: this is $dot(epsilon)^*$ |
| `hlo`, `hhi` | every start over-strain lies between `lo` and `hi` |
| `h : IsBars E φ f P m T ε σ c` | the functions `ε`, `σ`, `c` satisfy Eq. (1) on the dwell $[0, T]$ |
| `∀ i, ∀ t ∈ Icc 0 T` | for every slice and every $t$ with $0 <= t <= T$ |
| `overStrain E s σ i` | $q_i = (sigma_i (0) - sigma_i^*) \/ E_i$ |
| the last line | $abs(c_i (t) - (epsilon(t) - epsilon(0)) - q_i) <= "hi" - "lo"$ |

Three things are worth noticing. The steady state is a *hypothesis*: Lean is told that stresses `s` with the two properties exist, and does not construct them. The bounds `lo` and `hi` need not be the exact smallest and largest over-strain; taking them exact gives $a$. And `IsBars` is itself a definition that can be opened: it lists the five lines of Eq. (1), with the creep line written as a right derivative (`HasDerivWithinAt ... (Ici t) t`, a derivative within the half-line from $t$ onwards). The file `docs/statements.md` in the repository lists every statement in this form.

## Where the bound of Eq. (3) comes from

This is Theorem 9 of Part II. Propositions 2 and 3 are corollaries of it, so it is the real content of the first half of the paper.

**Statement.** Let every creep law be non-decreasing and let a steady state $sigma_i^*$, $dot(epsilon)^*$ exist. Then at every instant of the dwell $q_i - q_"max" <= c_i (t) - dot(epsilon)^* t <= q_i - q_"min"$ and $abs(sigma_i (t) - sigma_i^*) <= E_i a$.

**Step 1: an identity.** Write compatibility at time $t$ and at time 0, where $c_i = 0$, and subtract. The mismatch $m_i$ cancels:

::: equation
(sigma_i (t) - sigma_i (0)) / (E_i) + c_i (t) = epsilon(t) - epsilon(0)
:::

Add $q_i = (sigma_i (0) - sigma_i^*) \/ E_i$ to both sides and move $c_i$ across; then add and subtract $dot(epsilon)^* t$:

::: equation
(sigma_i (t) - sigma_i^*) / (E_i) = underbrace(q_i - c_i (t) + dot(epsilon)^* t, h_i (t)) + underbrace(epsilon(t) - epsilon(0) - dot(epsilon)^* t, g(t))
:::

The left side is the current over-strain of slice $i$. On the right, $h_i$ belongs to the slice and $g$ is the same for every slice. So at any instant the slices are ranked by over-strain exactly as they are ranked by $h_i$.

**Step 2: the top slice cannot rise.** Take the slice $k$ with the largest $h_k$ at some instant. By Step 1 it has the largest over-strain, and by the equilibrium inequality of Section 3.3 that over-strain is not negative: $sigma_k >= sigma_k^*$. The creep law is non-decreasing, so $f_k (sigma_k) >= f_k (sigma_k^*) = dot(epsilon)^*$. Therefore

::: equation
D^+ h_k = -f_k (sigma_k) + dot(epsilon)^* <= 0
:::

This is the mechanics in one line: the most over-stressed slice creeps at least as fast as the steady state, so its creep strain gains on the steady-state line and its over-strain falls.

**Step 3: apply the fence.** Since $c_i (0) = 0$, the starting values are $h_i (0) = q_i$, the largest being $q_"max"$. By Section 3.4, $h_i (t) <= q_"max"$ for every slice and every $t$. The mirror argument on the slice with the smallest $h_i$ (which is at or below its steady-state stress, creeps no faster than $dot(epsilon)^*$, and so cannot fall) gives $h_i (t) >= q_"min"$. Writing out $h_i$:

::: equation
q_"min" <= q_i - c_i (t) + dot(epsilon)^* t <= q_"max"
:::

which rearranges to the first part of Eq. (3).

**Step 4: the stresses.** At time $t$ pick a slice $k$ that is at or above its steady-state stress; one exists. Step 1 gives $0 <= h_k + g$, so $g >= -h_k >= -q_"max"$. Pick a slice at or below its steady-state stress in the same way: $g <= -q_"min"$. So $-q_"max" <= g(t) <= -q_"min"$. This is itself a result: the strain the test records, $epsilon(t) - epsilon(0)$, stays within the band $[-q_"max", -q_"min"]$ of the steady-state line. Finally the over-strain of any slice is $h_i + g$, which lies between $q_"min" - q_"max" = -a$ and $q_"max" - q_"min" = a$. Multiply by $E_i$. $square$

**What each hypothesis does.** Non-decreasing creep laws are used once, in Step 2. Positive moduli and shares are used in the equilibrium inequality. The existence of a steady state is assumed, not proved, for general laws; for Norton creep with one exponent it is the explicit $sigma_i^* = r kappa_i$. Constant load is used when the two sets of stresses are said to carry the same $P$. Nothing else is used: no particular creep law, no equal exponents, no smallness of the layer, and no bound on time.

**What it does not say.** It does not say the stresses move one way. With three or more slices a middle slice can rise and then fall; Part II gives an example. It bounds how far, not in which direction.

## Proposition 1: the creep strain of a slice

**Statement (Eq. (4)).**

::: equation
c_i (t) = epsilon(t) - epsilon(0) - (sigma_i (t) - sigma_i (0)) / (E_i)
:::

**Proof.** This is Step 1 above before anything was added: compatibility at $t$ minus compatibility at 0. $square$

**Reading.** The creep strain of a slice is the strain the specimen has gained, plus the elastic strain the slice has given up. A slice that sheds stress has crept *more* than the specimen; one that gains stress has crept *less*. The proof uses the compatibility line of Eq. (1) at two instants and nothing else. The creep law does not enter, so the identity survives if the creep law changes during the dwell. Corollary 7 depends on exactly that.

**With numbers.** The modulus of the cast as received is 146 GPa (Part II). A slice that sheds 100 MPa during the dwell has crept $100 \/ 146 000 = 0.07 %$ more than the specimen records. That is an illustration, not a case in the paper; it shows the scale. Stress changes of 100 to 250 MPa move the creep strain by 0.07 to 0.17 %, against creep strains at interruption of 0.19 to 1.5 %.

## Proposition 2: the specimen records the creep strain of every slice

**Statement (Eq. (5)).** With non-decreasing creep laws and a steady state for the load,

::: equation
abs(c_i (t) - (epsilon(t) - epsilon(0)) - q_i) <= a
:::

**Proof.** By Proposition 1, $c_i (t) - (epsilon(t) - epsilon(0)) = -(sigma_i (t) - sigma_i (0)) \/ E_i$. Subtract $q_i = (sigma_i (0) - sigma_i^*) \/ E_i$. The $sigma_i (0)$ terms cancel:

::: equation
c_i (t) - (epsilon(t) - epsilon(0)) - q_i = -(sigma_i (t) - sigma_i^*) / (E_i)
:::

The absolute value of the right side is at most $a$ by the stress bound of Eq. (3). $square$

**Reading.** Two corrections separate the creep strain of a slice from the measured creep strain. The first, $q_i$, is known and has a sign: an over-stressed layer ends up with more creep strain than the specimen, by the elastic strain it had to shed. The second, $a$, is an uncertainty: it covers not knowing how far redistribution has gone at the moment of interruption. Both are elastic strains fixed at loading. Neither grows with time, so the longer the test, the smaller they are beside the creep strain.

**With numbers.** Part II puts the start over-strain of the layer in the published tests between -0.05 and +0.2 % strain, and the allowance at up to 0.2 %. So a specimen interrupted at 1.0 % creep strain has a layer at 1.0 % plus something between -0.05 and +0.2 %, give or take up to 0.2 %. That is good enough to read the published strains as strains of the layer, and it is weakest for the earliest interruption at 0.19 %, where the corrections are as large as the strain.

**Why this matters.** Without it, the surface creep strain would have to be computed from a layer creep law that nobody has measured directly. With it, the extensometer reading is the layer's creep strain, and the unknown strength of the layer drops out of the strain side of the damage sum.

## Proposition 3: slices crack in the order of their ductilities

**Statement.** Under the conditions of Proposition 2, give each slice a constant ductility $d_i$, so that its damage is $c_i \/ d_i$. If $d_i + 2a <= d_j$, then slice $i$ has reached unit damage by the time slice $j$ does.

**Proof.** From the first part of Eq. (3), used as a lower bound for slice $i$ and an upper bound for slice $j$:

::: equation
c_i (t) >= dot(epsilon)^* t + q_i - q_"max", quad c_j (t) <= dot(epsilon)^* t + q_j - q_"min"
:::

Subtract. The steady-state line cancels:

::: equation
c_i (t) - c_j (t) >= (q_i - q_j) - (q_"max" - q_"min") >= -a - a = -2a
:::

using $q_i - q_j >= q_"min" - q_"max" = -a$. So at the instant when $c_j >= d_j$, we have $c_i >= d_j - 2a >= d_i$. $square$

The same two inequalities, set equal to $d_i$ at the instant $t_i$ when slice $i$ reaches unit damage, bracket that instant:

::: equation
(d_i - q_i + q_"min") / (dot(epsilon)^*) <= t_i <= (d_i - q_i + q_"max") / (dot(epsilon)^*)
:::

**Reading.** The creep strengths $kappa_i$ appear nowhere in the statement. A strong layer does carry more stress, but it is still dragged along at the strain rate of the section, so with a ductility that does not depend on stress its strength gives it no protection. Strength matters only through $dot(epsilon)^*$, the rate of the whole section, which sets the clock for every slice alike.

**With numbers.** With $a$ up to 0.2 %, the proposition orders two slices whose ductilities differ by 0.4 % strain or more. A slice at 0.3 % and one at 1.4 % are ordered; two slices at 1.2 and 1.4 % are not, and may reach unit damage in either order.

**What it does not cover.** A ductility that depends on stress or rate. That is Proposition 4.

## Proposition 4: stress-modified ductility in the steady state

**Statement (Eq. (6)).** Let every slice creep by Norton's law with one exponent $n$ and have the ductility $epsilon_f = C_i dot(epsilon)^(n_1) sigma^(-m_1)$. In the steady state:

::: equation
dot(D)_i = (dot(epsilon)^*)^(1 - n_1) (sigma_i^*)^(m_1) / (C_i), quad (dot(D)_i) / (dot(D)_j) = (C_j) / (C_i) ((kappa_i) / (kappa_j))^(m_1)
:::

and, if the slices of a layer share one constant $C$, the damage rate of slice $i$ is $(kappa_i \/ overline(kappa))^(m_1)$ times that of the uniform layer with the area-mean strength $overline(kappa)$; for $m_1 >= 0$ that factor is at least one in the strongest slice.

**Proof of (i).** The damage rate is creep rate over ductility:

::: equation
dot(D) = (dot(epsilon)) / (C dot(epsilon)^(n_1) sigma^(-m_1)) = (dot(epsilon)^(1 - n_1) sigma^(m_1)) / C
:::

In the steady state put $dot(epsilon) = dot(epsilon)^*$, the same in every slice, and $sigma = sigma_i^* = r kappa_i$. In the ratio of two slices the common rate and $r^(m_1)$ cancel. $square$

**Proof of (ii).** Part II's Theorem 11 says the uniform layer of strength $overline(kappa) = (1 \/ Phi) sum_(i in L) phi_i kappa_i$ leaves the rest of the structure unchanged, because the layer enters $r = P \/ sum_j phi_j kappa_j$ only through $sum_(i in L) phi_i kappa_i = Phi overline(kappa)$. So the uniform layer has the same $r$, the same rate $r^n$, and the stress $r overline(kappa)$. Its damage rate is that of (i) with $overline(kappa)$ for $kappa_i$, and the ratio is $(kappa_i \/ overline(kappa))^(m_1)$. The strongest slice has $kappa_i >= overline(kappa)$, because a mean cannot exceed its largest member, and raising a number that is at least one to a non-negative power keeps it at least one. $square$

**Reading.** The uniform layer is exact for what the structure does (creep rate, load carried by the layer) and wrong for what happens inside the layer. The error is a power of a stress ratio, and the power is the stress exponent of the ductility, so a modest stress ratio becomes a large damage ratio.

**With numbers.** Spindler's published fit has $n_1 = 0.84$ and $m_1 = 4.33$. The damage rate then goes as $dot(epsilon)^(0.16) sigma^(4.33)$: almost independent of rate, steeply dependent on stress. With creep strength proportional to hardness, the surface is 1.23 to 1.45 times as strong as the mean of the layer (Part II). Then $1.23^(4.33) = 2.5$ and $1.45^(4.33) = 5.0$, which is the paper's "2.5 to 5.0".

**What each hypothesis does.** Norton's law with one exponent gives $sigma_i^* prop kappa_i$; with different exponents the stress ratio would depend on load. The single constant $C$ in (ii) says the layer's ductility differs from slice to slice only through stress. "Steady state" matters: before it, the surface stress can be above or below $r kappa_i$ by up to $E_i a$. And the size, as opposed to the formula, needs strength to follow hardness, which is an assumption the paper flags each time.

## Proposition 5: the steady state of a round bar is uniaxial

Bars in parallel have axial stress only. A real specimen is a round bar whose rings also restrain each other sideways. The worry is that a hard case on a soft core sets up radial and hoop stress, changes the triaxiality, and through a multiaxial ductility rule changes the damage.

**Statement.** In a solid round bar in tension with a free surface, suppose the strain rates are creep rates only (as in a steady state, where stresses and hence elastic strains no longer change), with one axial rate $dot(epsilon)$ across the section, no volume change, and the Levy-Mises flow rule. Then $sigma_r = sigma_theta = 0$ at every radius, for any variation of the creep law with radius.

**Proof.** Four steps, each one line.

*Kinematics.* With radial displacement rate $u(r)$, the radial strain rate is $u'$ and the hoop strain rate is $u\/r$. No volume change means the three strain rates sum to zero:

::: equation
u' + u / r + dot(epsilon) = 0
:::

By Section 3.5 the solution finite on the axis is $u = -dot(epsilon) r \/ 2$. Hence $u' = u\/r = -dot(epsilon) \/ 2$: the radial and hoop creep rates are equal at every radius. Note that no material property has been used.

*Flow rule.* Levy-Mises makes each creep rate proportional to the corresponding deviatoric stress, with a positive factor $lambda$ (three halves of the equivalent rate over the von Mises stress). Differences of deviatoric stresses are differences of stresses, so

::: equation
dot(epsilon)_r - dot(epsilon)_theta = lambda (sigma_r - sigma_theta)
:::

The left side is zero and $lambda > 0$, so $sigma_r = sigma_theta$.

*Equilibrium.* Radial equilibrium of a ring is $r sigma_r ' = sigma_theta - sigma_r$. The right side is zero, so $sigma_r$ is constant along the radius.

*Boundary.* The surface is free, $sigma_r (b) = 0$. So the constant is zero, and with it $sigma_theta$. $square$

With $sigma_r = sigma_theta = 0$ the von Mises stress equals the axial stress, the triaxiality is one third, and Spindler's factor $exp[p(1 - sigma_1 \/ overline(sigma)) + q(1\/2 - 3 sigma_h \/ (2 overline(sigma)))]$ has exponent $p dot 0 + q(1\/2 - 1\/2) = 0$, so it equals one.

**Reading.** In the steady state each ring is in pure uniaxial tension at its own axial stress, and the bars-in-parallel results of Parts II and III apply to a round bar unchanged. The reason is kinematic: a solid bar stretching uniformly can only contract sideways in one way, which is the way a uniaxially loaded incompressible material wants to contract anyway. Grading the strength changes how the axial load is shared and nothing else.

**A caveat the paper states.** Lean checks the steps separately. T1 is the kinematics; T2 takes "radial and hoop creep rates are equal" as a hypothesis and derives zero stresses; T3 is the triaxiality and Spindler's factor. That the uniaxial state is consistent with those rates is checked by computer algebra, not Lean.

**What it does not say.** Anything about the time before the steady state. Then elastic strains are still changing, the strain rates are not creep rates alone, and sideways stresses exist. That is Proposition 6.

## Proposition 6: hoop stress in a thin layer before the steady state

**Statement (Eq. (7)).** A thin layer on a core, both with modulus $E$ and Poisson's ratio $nu$. Inelastic strains are axial with a sideways contraction of half. The core is in uniaxial tension $sigma_B$; the layer has no radial stress and takes the axial and hoop strains of the core. Then, with $sigma_z$ the axial stress of the layer,

::: equation
sigma_theta = -(1 - 2 nu) / (2 - nu) (sigma_z - sigma_B)
:::

**Proof.** Let $e_B$ and $e_L$ be the axial inelastic strains (plastic plus creep) of core and layer. The core is uniaxial, so its axial strain is $sigma_B \/ E + e_B$ and its hoop strain is $-nu sigma_B \/ E - e_B \/ 2$. The layer is in plane stress with $sigma_z$ and $sigma_theta$, so by Hooke's law its axial strain is $(sigma_z - nu sigma_theta) \/ E + e_L$ and its hoop strain is $(sigma_theta - nu sigma_z) \/ E - e_L \/ 2$. Setting layer equal to core in each direction and multiplying by $E$, with $m = E(e_B - e_L)$:

::: equation
sigma_z - nu sigma_theta = sigma_B + m, quad sigma_theta - nu sigma_z = -nu sigma_B - m / 2
:::

Add twice the second to the first; $m$ cancels:

::: equation
(1 - 2 nu) sigma_z + (2 - nu) sigma_theta = (1 - 2 nu) sigma_B
:::

Solve for $sigma_theta$. $square$

Substituting back gives the second relation in the Lean statement, $sigma_z - sigma_B = (1 - nu\/2) \/ (1 - nu^2) dot m$: the extra axial stress of the layer is set by how much less inelastic strain it has than the core.

**Reading.** A layer that carries more axial stress than the core has less inelastic strain than the core ($m > 0$). The core has therefore contracted sideways more than the layer would by itself, and the layer, bonded to it, is squeezed in the hoop direction. The effect comes entirely from the difference between the elastic contraction ratio $nu$ and the inelastic one of a half, which is why it vanishes for $nu = 1\/2$.

**With numbers.** For $nu = 0.3$ the factor is $(1 - 0.6) \/ (2 - 0.3) = 0.4 \/ 1.7 = 4\/17 = 0.235$. The ring solver of Section 6 gives 0.20 to 0.23 for the published layers, a little less because the real layers are not infinitely thin and do creep sideways. At 240 MPa that is a hoop compression of 33 to 87 MPa at the surface.

**Why compression helps.** Hoop compression lowers the mean stress while slightly raising the von Mises stress, so the triaxiality falls (to 0.79 to 0.88 of its uniaxial value in the solver) and a multiaxial ductility rule gives a higher ductility. The damage counted at the surface comes out at 0.93 to 0.98 of the uniaxial count. This agrees with what is already known for uniaxial specimens: the effect is small, and ignoring it is slightly on the safe side for the layer.

**One more term for Proposition 2.** With three stresses the elastic axial strain of a ring is $(sigma_z - nu(sigma_r + sigma_theta)) \/ E$, so Eq. (4) gains the term $nu(sigma_r + sigma_theta) \/ E$. In the solver it is at most 0.02 % strain, to be added to the allowance.

## Corollary 7: a layer that hardens under load

The tested specimens were carburised first and loaded afterwards. In plant the load comes first and the layer grows under it. The question is whether damage read from the tests transfers.

**Statement (Eq. (8)).** All slices have one modulus $E$ and are loaded while still alike, so each starts at the mean stress $P$. A layer of share $phi$ then hardens, to a creep strength $rho$ times that of the bulk. While the layer stress $sigma_L$ stays between $P$ and its final steady-state value,

::: equation
0 <= epsilon(t) - epsilon(0) - c_L (t) = (sigma_L (t) - P) / E <= (P(rho - 1)(1 - phi)) / (E(1 + phi(rho - 1)))
:::

**Proof.** *The equality* is Proposition 1 for the layer with $sigma_L (0) = P$ and $E_L = E$, rearranged. Proposition 1 used only compatibility at two instants, so it holds although the layer's creep law is changing as it hardens.

*The left inequality* is $sigma_L >= P$.

*The right inequality* is $sigma_L <= sigma_L^*$, with the final steady state worked out for two bars. The steady stresses are in the ratio of the strengths, $sigma_L^* = rho sigma_B^*$, and carry the load, $phi sigma_L^* + (1 - phi) sigma_B^* = P$. So

::: equation
sigma_B^* = P / (1 + phi(rho - 1)), quad sigma_L^* = (rho P) / (1 + phi(rho - 1)), quad sigma_L^* - P = (P(rho - 1)(1 - phi)) / (1 + phi(rho - 1))
:::

Divide the last by $E$. $square$

**Reading.** A layer formed under load starts at the stress of the metal around it and has to *gain* stress as it hardens. Gaining stress means gaining elastic strain, and since the total strain is shared, that elastic strain is creep strain the layer did not have to undergo. So the layer lags the section, and the lag is the elastic strain of the stress it has picked up, which can never be more than the elastic strain of the full steady-state difference.

**With numbers.** Take the paper's layer share $phi = 0.077$, $P = 240$ MPa and $rho = 2.00$. Then $1 + phi(rho - 1) = 1.077$, $sigma_L^* = 480 \/ 1.077 = 446$ MPa, and the bound is $(446 - 240) \/ 146 000 = 0.14 %$, as in Table 4. Across $rho$ = 1.75 to 2.27 it is 0.11 to 0.18 % at 240 MPa, and it scales with $P$: 0.045 to 0.073 % at 100 MPa.

**The comparison with the tests.** A pre-carburised layer has $c_L - (epsilon - epsilon(0))$ of about $q_L$, up to +0.2 %. A layer hardened under load has it between zero and -0.18 %. The gap, at the same creep strain of the section, is up to about 0.4 % strain. Against an effective ductility below 1.5 % through the layer, that is a real difference, and it says the pre-carburised test is the harsher one for the layer when the layer starts over-stressed.

**Where the proof stops.** The condition "$sigma_L$ stays between $P$ and $sigma_L^*$" is the weak point, and the paper says so. For a uniform layer hardened in one step it is Part II's Theorem 3 (the bulk is the bar that starts above its steady-state stress, so it sheds stress one way and the layer gains it one way without overshoot). For a layer that hardens gradually it is *observed in the solver*, at three rates of hardening, and not proved. There is no Lean statement for the corollary itself. Two further limits are in the paper: damage accumulated by the surface while it was still bulk material is not counted, and the lag shrinks in proportion at plant stresses.

## How the test data are analysed

Sections 3 and 4 are data analysis. No theorem is involved beyond Proposition 2, which licenses reading the interruption strain as the layer's strain. The statistics are simple, and it helps to know exactly what each number is.

**Strain or time (Table 2).** Within one cast and treatment, creep strain and duration rise together, so a plain correlation cannot separate them. The paper uses pairs of tests interrupted at the same creep strain but run at different stresses. For each pair the ratio of average creep rates is the inverse ratio of durations: for the first row, 695 h against 192 h gives 3.6. Nine pairs have rate ratios of 2.8 to 49 and crack-depth ratios of 0.83 to 1.5. If cracking were controlled by time at temperature, a test 49 times longer would not have cracks only 1.3 times deeper. The slower test is deeper in eight of nine pairs, so there is some effect of time or rate, and the paper says so; it is small beside the scatter of depths within one specimen, which is about half the mean.

**The effective ductility (Table 1).** The reading is: if a slice cracks when its creep strain reaches its ductility, and all slices have the specimen's creep strain (Proposition 2), then at creep strain $epsilon$ the crack front sits at the depth $x$ where $d(x) = epsilon$. Plotting interruption strain against mean crack depth therefore traces $d(x)$ directly. A least-squares line through those points, read at $x = 0$ and at the carburised depth, gives -0.49 to 0.27 % and 1.36 to 1.44 % for the three treatments with six or more tests. A negative intercept is not a negative ductility: it is a straight line extrapolated through scattered points, and the paper reads it as zero within the scatter. The supporting fact is direct: the earliest interruption, at 0.19 %, already has a mean crack 45 µm deep.

::: figure cracking
The figure of the paper: crack depth over carburised depth against creep strain at interruption, for the four casts and treatments. The line is the straight-line fit of Table 1.
:::

**Why "effective".** Three things the model leaves out all act near the surface: a crack concentrates stress ahead of itself, the allowance is as large as the strain there, and cracked slices shed load. The paper lists these and does not claim $d(x)$ is a material property.

**Plastic strain on loading.** The rank correlation (Spearman's: the ordinary correlation applied to the ranks of the values, which detects any monotone relation and is not thrown by outliers) between loading strain and crack depth is -0.55 to 0.37, changing sign between treatments. That is no consistent relation.

**The published ductility at the local stress (Table 3).** For each test the paper evaluates Spindler's $C dot(epsilon)^(n_1) sigma^(-m_1)$, fitted to another cast at 570 to 700 °C, at the steady-state stress $r kappa(x)$ of the slice at the mean crack depth, with the test's average creep rate. Nothing is adjusted. The ratio of the observed interruption strain to that prediction is then summarised three ways:

- **Median** 1.2 to 2.0: the level is right within a factor of two.
- **Scatter factor** about 3: the exponential of the standard deviation of the logarithm of the ratio, so one standard deviation is a factor of three either way.
- **Trend** -0.59 to -0.66: the slope of log ratio against log rate. A slope of zero would mean the published rate dependence matches the cracking. Other things equal, a slope of $-n_1 = -0.84$ would mean the strain at cracking does not depend on rate at all. The observed slope is most of the way to the second, which is the Table 2 finding again from a different direction. (Stress and rate vary together in these tests, so this reading is indicative, not exact.)

The **stress exponent from the cracking**, 3.0 to 4.8, is the slope of log interruption strain against log local strength at the crack depth, with sign changed. It brackets the published 4.33. So the published law has the stress dependence about right and the rate dependence wrong for this layer, which is what a ductility on a lower shelf in rate would look like. Every number in this paragraph depends on creep strength following hardness and on the assumed profile shapes (linear, exponential, erfc), which is why the table has three rows.

## What is and is not shown

| Statement | Status |
|---|---|
| Eqs. (3), (4), (5), Proposition 3 | Proved for the model, for any non-decreasing creep laws; checked in Lean |
| Eq. (6) and the factor $(kappa_i \/ overline(kappa))^(m_1)$ | Proved for Norton creep with one exponent in the steady state; checked in Lean |
| Steady round bar is uniaxial; thin-layer hoop stress | Proved; checked in Lean, with one consistency step by computer algebra |
| Eq. (8) | Identity proved; its condition proved for a layer hardened at once, observed in the solver for gradual hardening |
| Cracking follows strain, not rate | Published data from one laboratory, 23 tests, nine matched pairs |
| Effective ductility profile | Published data read through Proposition 2; effective, not a material property |
| Factor 2.5 to 5.0 | Formula proved; size assumes a published ductility law from another cast and strength proportional to hardness |
| Sideways stresses change damage by a few per cent | Solver, for the four published layers at 240 MPa |

The model has no cracks in it: a cracked slice still carries load and raises no stress ahead of itself. Loading is uniaxial. The hardness profiles are assumed shapes between a published peak and a published depth. Crack depths were read from the accepted manuscript of the source paper and have not been checked against the journal version by a person. Pressurised cylinders, where the multiaxial stress does not die away, are Part IV.

## Notation

| Symbol | Meaning |
|---|---|
| $phi_i$, $E_i$, $sigma_i$, $c_i$, $m_i$ | Area share, modulus, stress, creep strain in the dwell and mismatch strain of slice $i$ |
| $P$, $epsilon$ | Mean stress on the section; total strain, the same in every slice |
| $f_i$, $A_i$, $n$ | Creep law of slice $i$; Norton coefficient and exponent |
| $kappa_i = A_i^(-1\/n)$, $overline(kappa)$ | Creep strength of a slice; its area mean over the layer |
| $sigma_i^*$, $dot(epsilon)^*$, $r$ | Steady-state stress, steady-state rate, and $r = sigma_i^* \/ kappa_i$ |
| $q_i$, $a$ | Start over-strain of slice $i$; allowance $q_"max" - q_"min"$ |
| $h_i$, $g$ | The slice part and the common part of the current over-strain (Section 4) |
| $d_i$ | Ductility of slice $i$ when it does not depend on stress or rate |
| $C_i$, $n_1$, $m_1$ | Constants of the stress-modified ductility $C_i dot(epsilon)^(n_1) sigma^(-m_1)$ |
| $dot(D)_i$ | Damage rate of slice $i$ |
| $sigma_z$, $sigma_r$, $sigma_theta$, $sigma_B$ | Axial, radial and hoop stress in a ring; axial stress of the core |
| $nu$, $e_B$, $e_L$ | Poisson's ratio; axial inelastic strain of core and layer |
| $rho$, $phi$, $sigma_L$, $c_L$ | Strength ratio, area share, stress and creep strain of a uniform layer |
| $D^+$ | Right derivative |
| D1 to D5, T1 to T4 | Labels of the Lean statements; their text is in `docs/statements.md` |
