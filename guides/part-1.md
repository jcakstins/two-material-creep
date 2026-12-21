title: A reader's guide to Part I
subtitle: Elastic follow-up and creep damage in a dwell: the mathematics, step by step
date: Guide, 19 December 2026
byline: A companion to the paper by **Janis Cakstins**
status: A guide to Part I of the series *Machine-checked creep mechanics*, for a reader who knows creep assessment but not proofs. It adds no results: it states each result and walks through its proof. Written by Claude, an AI model made by Anthropic, at the author's request. Where the two differ, the paper is right.
---

## What the paper claims

Part I studies one dwell of a creep-fatigue cycle at one point: a stress that relaxes with elastic follow-up, and ductility exhaustion integrated along it. Its claims are listed here with the kind of evidence behind each. Result and equation numbers are those of the paper. "Not found" means not found in the literature reviewed, which did not include R5 itself.

1. **The master curve (Theorem 14).** For Norton creep, a constant follow-up factor and the stress-modified ductility between its shelves, the damage of a dwell is $d_c = d_"ref" Phi(x)$: a reference damage that contains no creep law, times one function of the relaxation ratio $x = sigma_T \/ sigma_0$. *Proved, on paper and in Lean. Not found.*
2. **One worst creep rate, and a bound (Theorem 15).** For $0 < n_1 < 1$ and $m_1 >= 0$ the curve $Phi$ has exactly one maximum, at a ratio $x^*$ fixed by $n$, $n_1$ and $m_1$. The creep coefficient that gives the most damage is the one that relaxes the stress to $x^* sigma_0$, and $d_c <= kappa d_"ref"$ with $kappa = Phi(x^*)$ for every creep coefficient. For $n = 8.2$, $n_1 = 0.28$, $m_1 = 0$: $x^* = 0.454$, $kappa = 0.487$. *Proved, on paper and in Lean. Not found.*
3. **A working bound with shelves (Corollary 16).** With a lower shelf $epsilon_L$ and an upper shelf $epsilon_U$, $d_c <= min(Z sigma_0 \/ (E epsilon_L), kappa d_"ref" + Z sigma_0 \/ (E epsilon_U))$. *Proved for Norton creep. For the full creep law with primary creep it is a numerical observation: no case above the bound in 594.*
4. **Where items 1 to 3 stop (Theorem 17).** If a mean stress $sigma_h$ is held while the equivalent stress relaxes, and the multiaxial ductility factor is of the exponential kind, the bound is lost for any $sigma_h > 0$, and from a stated level of constraint the fastest creep law is the worst case again. *Proved. The ingredients are known; the statement for one dwell was not found.*
5. **The mechanism (Proposition 13).** $A thin partial d_c \/ partial A = T D(sigma_T) - n_1 d_c$: a faster creep law adds the damage rate at the end of the dwell and removes the fraction $n_1$ of the damage. *Proved.*
6. **The rules that assessments already use, with exact conditions (Lemma 1 to Proposition 12).** A larger $Z$ is the conservative choice exactly when the damage rate does not fall with stress, which for Norton creep and the stress-modified ductility is $n_1 <= 1 + m_1 \/ n$; neglecting relaxation is a bound; the rule extends to a primary load, a bounding cycle and separable strain hardening, and fails for a general hardening law. *Proved. Known rules; the exact conditions and the counterexample are what the paper adds.*
7. **Sizes (numerical study, public Type 316H data at 550 °C).** With the full creep law the most damaging creep rate of a band from 0.17 to 6 times the mean gives at most 1 % more damage than the fastest for $Z = 3$, 13 % for $Z = 1$, and a factor of up to 5.6 with the published stress-modified fit of one cast. The bound is 2.0 to 5.1 times the damage with the mean creep law. *Computed; sizes in a model, with ductility constants that are not those of an assessment.*
8. **Tests.** With nothing fitted, the relaxation model reproduces 17 of 18 published relaxation tests within 16 MPa and misses one low-stress test by 22 MPa. *No published test was found that measures the damage results of items 1 to 5.*

::: note The concepts behind this
This guide assumes the mechanics and explains the mathematics. If elastic follow-up, ductility exhaustion or the stress-modified ductility have faded, the companion *Background* guide in this folder goes through them in textbook order with the literature.
:::

## The model in equations

All quantities are scalars. For a multiaxial state they are read as von Mises equivalent stress and creep strain, with $overline(E) = 3 E \/ (2 (1 + nu))$ in place of Young's modulus. The study uses $E = 160$ GPa and $nu = 0.3$, so $overline(E) = 184.6$ GPa in the damage calculations.

**Relaxation with follow-up (the paper's Eq. (1)).** The creep rate is $dot(epsilon)_c = f(sigma)$, and R5 ties it to the stress rate by $dot(epsilon)_c + (Z \/ E) dot(sigma) = 0$:

::: equation
D^+ sigma(t) = -E/Z(t) f(sigma(t)), quad sigma(0) = sigma_0
:::

A *dwell* of length $T$ from $sigma_0$ is a function $sigma$, continuous on $[0, T]$, that satisfies this at every $t$ in $[0, T)$. The factor $Z$ may vary in time unless a result says otherwise. $D^+$ is a right derivative, explained in the next section.

**Primary load (Eq. (2)).** Only the creep rate in excess of the rate at the primary stress $sigma_"ss"$ relaxes the stress; strain and damage use the full rate $f(sigma)$:

::: equation
D^+ sigma(t) = -E/Z_s (f(sigma(t)) - f(sigma_"ss")), quad sigma(0) = sigma_0 >= sigma_"ss"
:::

**Strain hardening (Eq. (3)).** With a rate $F(sigma, e)$ that depends on the creep strain $e$, a constant $Z$ and a creep strain $epsilon_0$ carried in, the unknown is the creep strain $epsilon(t)$ of the dwell, and $sigma = sigma_0 - (E \/ Z) epsilon$:

::: equation
D^+ epsilon(t) = F(sigma_0 - E/Z epsilon(t), epsilon_0 + epsilon(t)), quad epsilon(0) = 0
:::

**Damage (Eq. (4)) and ductility (Eq. (5)).**

::: equation
d_c = integral_0^T D(sigma(t)) dif t, quad D(sigma) = f(sigma) / (epsilon_f (f(sigma), sigma)), quad epsilon_f = C dot(epsilon)_c^(n_1) sigma^(-m_1)
:::

$D$ is the damage rate. Two bounded forms of the ductility are used: $max(epsilon_L, min(epsilon_U, C dot(epsilon)_c^(n_1) sigma^(-m_1)))$ with constant shelves, and the form that public notes quote from R5, $max(C dot(epsilon)_c^(n_1) sigma^(-m_1), min(epsilon_L, C_2 sigma^(-m_2)))$.

**Norton creep (Eq. (6)).** For $f = A sigma^n$ with $n > 1$, constant $Z$ and $sigma_0 > 0$ the dwell is known in closed form:

::: equation
sigma(t) = (sigma_0^(1-n) + (n - 1) (E A)/Z t)^(-1/(n-1))
:::

Three features of the model matter for reading the theorems. First, $Z$ and $sigma_0$ are inputs; the paper does not calculate them. Second, damage does not feed back on deformation, so the stress history is the same whatever the ductility. Third, the multiaxial ductility factor is a constant, absorbed in $C$, which is true when all stress components relax in proportion; Theorem 17 is about the case when they do not.

## The mathematics the proofs use

The proofs use calculus in one variable and one idea from the theory of differential equations. This section sets out the tools, so that the proofs that follow can name them.

### Hypotheses, and what they exclude

Each theorem has the form "if these hypotheses hold, this conclusion follows". The hypotheses are part of the result: a theorem says nothing about a case outside them, and much of the paper's value lies in how few there are.

| Hypothesis | What it allows and what it excludes |
|---|---|
| $f$ non-decreasing in stress | Allows any creep law that does not slow down as stress rises: power laws, sinh laws, a threshold stress, a change of mechanism, kinks. No smoothness is asked. |
| $f(0) = 0$ | No creep at zero stress. It keeps the stress from relaxing below zero. |
| $f$ continuous | Asked only where an integral over stress is used (Proposition 7 and what rests on it). |
| $Z$ constant | Needed for every closed form and for the change of variable from time to stress. The ordering results (Theorem 4, Corollary 5) allow $Z(t)$. |
| Norton creep, $n > 1$ | Needed for Theorems 14 to 17. Excludes primary creep and strain hardening, and so the creep law that assessments use. |
| Ductility between its shelves | Theorems 14 and 15. Corollary 16 puts the shelves back as an inequality. |
| $0 < n_1 < 1$, $m_1 >= 0$ | Theorem 15. The ductility rises with strain rate, less than in proportion, and does not rise with stress. |
| A dwell exists | Assumed, except for Norton creep, where Eq. (6) is proved to be one. Uniqueness is proved (Proposition 3(i)). |

### The right derivative $D^+$

$D^+ g(t)$ is the limit of $(g(t + h) - g(t)) \/ h$ as $h$ decreases to zero: the slope looking forward in time. A function with an ordinary derivative has the same right derivative, so nothing is lost. What is gained is that the equations make sense when the creep law has a kink or $Z$ changes in a step. At the instant the stress passes the kink, $sigma(t)$ has a corner and no ordinary derivative, but it has a slope forward in time, and that is the only slope the arguments use.

### The comparison principle (Lemma 1)

This is the one tool behind every statement of the kind "this dwell has the higher stress throughout".

**Statement.** Let $u$ and $v$ be continuous on $[a, b]$ with right derivatives on $(a, b)$. If $u(a) <= v(a)$, and $D^+ u(t) <= D^+ v(t)$ at every instant at which $u(t) > v(t)$, then $u <= v$ on the whole of $[a, b]$.

In words: $u$ starts at or below $v$, and whenever it is above, it is not climbing faster. Then it can never be above. The difficulty in proving it is the case in which the two curves touch with equal slopes, and the proof handles that by giving $v$ a small head start.

**Proof, step by step.**

1. *Tilt $v$ upwards.* Fix $epsilon > 0$ and let $w(t) = v(t) + epsilon (1 + t - a)$. Then $u(a) < w(a)$ strictly, and $D^+ w = D^+ v + epsilon$.
2. *Find the first place where $u$ could pass $w$.* Let $c$ be the largest time such that $u <= w$ on $[a, c]$ (formally a supremum; continuity makes it attained, and $c > a$ because the inequality at $a$ is strict).
3. *Suppose $c < b$ and look at $c$.* The curves must touch there, $u(c) = w(c)$: if $u(c) < w(c)$, continuity would keep $u$ below $w$ a little longer, and $c$ would not be the largest such time.
4. *Use the hypothesis at $c$.* Since $w(c) > v(c)$, we have $u(c) > v(c)$, so the hypothesis applies: $D^+ u(c) <= D^+ v(c) < D^+ v(c) + epsilon = D^+ w(c)$.
5. *Contradiction.* The difference $w - u$ is zero at $c$ and has a positive right derivative there, so it is positive just after $c$. Then $u <= w$ beyond $c$, against the choice of $c$. So $c = b$.
6. *Remove the tilt.* $u(t) <= v(t) + epsilon (1 + b - a)$ on $[a, b]$ for every $epsilon > 0$, hence $u <= v$.

Steps 2 to 5 are a standard pattern: take the last time at which the claim holds, and show that it would hold a little longer. Step 1 is what makes the inequality in step 4 strict.

**How it is used.** Corollary 5(i) says that for constant $Z_1 <= Z_2$ and the same start stress, $sigma_1 <= sigma_2$ throughout. Take $u = sigma_1$ and $v = sigma_2$. They start equal. At an instant when $sigma_1 > sigma_2$: $f(sigma_1) >= f(sigma_2) >= 0$ because $f$ is non-decreasing and $sigma_2 >= 0$, and $E \/ Z_1 >= E \/ Z_2$, so

::: equation
D^+ sigma_1 = -E/Z_1 f(sigma_1) <= -E/Z_2 f(sigma_2) = D^+ sigma_2
:::

and the lemma gives $sigma_1 <= sigma_2$. Nothing was asked of $f$ except that it is non-decreasing. The usual comparison theorems for differential equations ask for a Lipschitz condition on the right-hand side; here the sign of the relaxation term does that work, because the derivative condition is needed only where $u$ is above $v$.

### Rescaling time in an equation without explicit time

If $sigma(t)$ solves $D^+ sigma = -(E \/ Z) k phi(sigma)$ with constant $Z$, then $v(t) = sigma(lambda t)$ solves the same equation with $k lambda$ in place of $k$, by the chain rule. With uniqueness (Proposition 3(i)), $v$ is *the* dwell for the slower law. So a factor on the creep law does not change the path of the stress; it changes how fast the path is run. For Norton creep this is visible in Eq. (6), where $A$ and $t$ appear only as the product $A t$. The paper calls $u = A t$ the creep clock.

### From an integral over time to an integral over stress

Along a dwell with constant $Z$, $dif sigma = -(E \/ Z) f(sigma) dif t$, that is $f dif t = -(Z \/ E) dif sigma$: the creep strain increment is $Z \/ E$ times the stress drop. So any integral over time whose integrand contains the creep rate as a factor becomes an integral over stress:

::: equation
integral_0^T G(sigma(t)) f(sigma(t)) dif t = Z/E integral_(sigma_T)^(sigma_0) G(s) dif s
:::

With $G = 1$ this is the creep strain of the dwell, $(Z \/ E)(sigma_0 - sigma_T)$ (Proposition 3(iii)). With $G = 1 \/ epsilon_f$ it is the damage (Proposition 7, Eq. (7)):

::: equation
d_c = Z/E integral_(sigma_T)^(sigma_0) (dif s)/(epsilon_f (f(s), s))
:::

For a constant ductility $epsilon_L$ this is the lower-shelf estimate of R5, $Z (sigma_0 - sigma_T) \/ (E epsilon_L)$. The rigorous version (Lemma 2(iii)) avoids dividing by $dif t$: it defines $H(s) = integral_(sigma_T)^s G$, notes that $t |-> H(sigma(t))$ has the right derivative $G(sigma) D^+ sigma$ by the chain rule, and integrates that. The creep law enters Eq. (7) in two places only: through the ductility, and through the lower limit $sigma_T$.

### Proving that a maximum is the only one

To show that $d_c$, as a function of $A$, has one maximum, the paper does not solve $partial d_c \/ partial A = 0$. It writes the derivative as a positive factor times a function $g$, and shows that $g$ starts at zero, rises, then falls for good and ends negative. A function of that shape crosses zero exactly once: it cannot cross while it is rising from zero, and once falling it can cross only once. Before the crossing the derivative is positive and after it negative, so $d_c$ rises to one peak and falls. The root itself is never found in closed form; only its existence and uniqueness are proved, and its value is computed numerically.

### Reading "for all", "there is" and "exactly when"

The order of the quantifiers carries meaning. Theorem 15 says: *there is* an $x^*$ in $(0, 1)$ such that *for all* positive $E$, $Z$, $sigma_0$, $T$, $C$ and $A$, a statement holds. Because $x^*$ is chosen before the other quantities, it cannot depend on them. That is the precise form of "the worst-case ratio depends only on the exponents". "Exactly when" (if and only if) is a claim in both directions: $A$ gives the most damage *exactly when* it relaxes the stress to $x^* sigma_0$ means that this $A$ is a maximiser and that no other is. "Sharp" means that the condition cannot be weakened: Theorem 8(iv) shows that when $n_1 > 1 + m_1 \/ n$ the rule fails.

### What Lean checks, and how to read a Lean statement

Lean is a program that accepts a theorem only if every step of its proof follows from the definitions and a small set of axioms. The 66 statements behind Part I are all accepted. Lean checks that the conclusion follows from the hypotheses as typed. It does not check that the definitions describe steel, that the numerical study is right, or that the prose of the paper says the same as the Lean text. The last is guarded separately: a script that shares no code with the proofs evaluates every statement at sample parameters (167 checks), and the paper will not typeset if a statement it cites is missing or unproved.

This is the comparison principle as Lean has it (file `lean/CreepLean/ODE/Comparison.lean`; the line breaks are adjusted to fit the page):

```lean
theorem comparison {u v u' v' : ℝ → ℝ} {a b : ℝ}
    (hu : ContinuousOn u (Icc a b))
    (hu' : ∀ t ∈ Ico a b,
        HasDerivWithinAt u (u' t) (Ici t) t)
    (hv : ContinuousOn v (Icc a b))
    (hv' : ∀ t ∈ Ico a b,
        HasDerivWithinAt v (v' t) (Ici t) t)
    (h0 : u a ≤ v a)
    (hcross : ∀ t ∈ Ico a b, v t < u t → u' t ≤ v' t) :
    ∀ t ∈ Icc a b, u t ≤ v t
```

| Lean text | Meaning |
|---|---|
| `{u v u' v' : ℝ → ℝ} {a b : ℝ}` | Four real functions of a real variable and two real numbers. `u'` is only a name; the hypothesis `hu'` is what makes it a derivative. |
| `(hu : ContinuousOn u (Icc a b))` | Hypothesis named `hu`: $u$ is continuous on $[a, b]$. `Icc` is an interval closed at both ends, `Ico` closed then open, `Ioo` open, `Ici t` is $[t, oo)$, `Ioi 0` is $(0, oo)$. |
| `∀ t ∈ Ico a b, HasDerivWithinAt u (u' t) (Ici t) t` | For every $t$ in $[a, b)$, $u$ has the derivative $u'(t)$ at $t$ when only points of $[t, oo)$ are used: the right derivative. `u t` is $u(t)$. |
| `(h0 : u a ≤ v a)` | $u(a) <= v(a)$. |
| `(hcross : ∀ t ∈ Ico a b, v t < u t → u' t ≤ v' t)` | At every instant at which $v(t) < u(t)$, $D^+ u(t) <= D^+ v(t)$. The arrow reads "implies". |
| `: ∀ t ∈ Icc a b, u t ≤ v t` | After the last colon, the conclusion: $u <= v$ on $[a, b]$. |

Everything in round brackets before the last colon is a hypothesis; what follows it is the conclusion; the proof comes after `:= by` and need not be read, because Lean has checked it. This version asks for the derivatives from $t = a$; a second one, `comparison_open`, asks for them only inside the interval and is Lemma 1 as printed. The quantifier order of the previous subsection is equally visible in the Lean text of Theorem 15(ii) (file `CreepScatter.lean`):

```lean
theorem worst_case_relaxation_ratio {n n₁ m₁ : ℝ}
    (hn : 1 < n) (hn₁ : 0 < n₁) (hn₁1 : n₁ < 1)
    (hm₁ : 0 ≤ m₁) :
    ∃ xstar ∈ Ioo (0 : ℝ) 1, ∀ E Z σ₀ T C A : ℝ,
      0 < E → 0 < Z → 0 < σ₀ → 0 < T → 0 < C → 0 < A →
      (IsMaxOn (fun A' =>
            nortonSmdeDamage E A' n Z σ₀ T C n₁ m₁)
          (Ioi 0) A ↔
        nortonRelax E A n Z σ₀ T = xstar * σ₀)
```

Here `∃` is "there is", `↔` is "exactly when", `IsMaxOn g (Ioi 0) A` says that $A$ maximises $g$ over all positive creep coefficients, `nortonSmdeDamage` is the damage integral of Eq. (4) along Eq. (6), and `nortonRelax ... T` is $sigma_T$.

## Proposition 13: the creep clock and Eq. (11)

**Statement.** Let $E > 0$ and $Z > 0$ be constant.

(i) Let $phi$ be non-decreasing with $phi(sigma_"eq") = 0$ and $sigma_"eq" <= sigma_0$, let $0 < k_1 <= k_2$, and let $sigma_i$ be the dwell from $sigma_0$ for the creep law $k_i phi$. Then $sigma_1 (t) = sigma_2 (k_1 t \/ k_2)$, and $k_1 integral_0^T g(sigma_1) dif t <= k_2 integral_0^T g(sigma_2) dif t$ for every $g$ that is non-decreasing and non-negative on $[sigma_"eq", sigma_0]$. Here $sigma_"eq"$ is the stress at which relaxation stops: zero without a primary load, $sigma_"ss"$ with one.

(ii) Hence, if the ductility is a positive function of stress only that does not rise with stress, multiplying the creep law by a factor of one or more cannot reduce the damage of a dwell.

(iii) For Norton creep with $n > 1$ and the ductility of Eq. (5) without shelves, $sigma(t) = S(A t)$ and (Eqs. (10) and (11))

::: equation
d_c = 1/(C A^(n_1)) integral_0^(A T) S(u)^p dif u, quad S(u) = (sigma_0^(1-n) + (n - 1) E/Z u)^(-1/(n-1)), quad p = n (1 - n_1) + m_1
:::

::: equation
A (partial d_c)/(partial A) = T D(sigma_T) - n_1 d_c
:::

(iv) If $n_1 <= 0$, the damage is non-decreasing in $A$.

**Proof of (i), by rescaling time.** Let $lambda = k_1 \/ k_2 <= 1$ and $v(t) = sigma_2 (lambda t)$. By the chain rule $D^+ v(t) = lambda D^+ sigma_2 (lambda t) = -(E \/ Z) k_1 phi(v(t))$, so $v$ is a dwell for the law $k_1 phi$, and by uniqueness $v = sigma_1$. Substituting $u = lambda t$ in the integral, $k_1 integral_0^T g(sigma_1 (t)) dif t = k_2 integral_0^(lambda T) g(sigma_2 (u)) dif u$, and extending the range from $lambda T$ to $T$ can only add because $g >= 0$. The two hypotheses on $g$ do different jobs: non-negativity gives the inequality, and monotonicity guarantees that the integrals exist, because a monotone function of a monotone stress history is integrable. For (ii), the damage is $k integral g(sigma) dif t$ with $g = f \/ e$, where $e$ is the ductility; $g$ is non-decreasing and non-negative, so (i) applies.

**Proof of (iii), step by step.**

**Step 1.** *The damage rate as a power of stress (Theorem 8(i)).* With $dot(epsilon)_c = A sigma^n$,

::: equation
D(sigma) = (A sigma^n)/(C (A sigma^n)^(n_1) sigma^(-m_1)) = (A^(1-n_1))/C sigma^(n - n n_1 + m_1) = (A^(1-n_1))/C sigma^p
:::

**Step 2.** *Change of variable to the creep clock.* $sigma(t) = S(A t)$ by Eq. (6). With $u = A t$, $dif t = dif u \/ A$:

::: equation
d_c = (A^(1-n_1))/C integral_0^T S(A t)^p dif t = (A^(-n_1))/C integral_0^(A T) S(u)^p dif u
:::

The creep coefficient now appears in two places: the factor $A^(-n_1)$, which is the ductility rising with the creep rate, and the upper limit $A T$, which is how far along the fixed stress path the dwell gets.

**Step 3.** *Differentiate in $A$.* The product rule, with the derivative of an integral with respect to its upper limit (the integrand at the limit, times the derivative of the limit, which is $T$):

::: equation
(partial d_c)/(partial A) = -n_1/A d_c + (A^(-n_1))/C T S(A T)^p = (T D(sigma_T) - n_1 d_c)/A
:::

because $(A^(-n_1) \/ C) S(A T)^p = D(sigma_T) \/ A$ by step 1. (iv) follows: if $n_1 <= 0$ both terms of the numerator are non-negative.

**How to read Eq. (11).** Divide by $d_c$: the fractional change of damage per fractional change of creep rate is $T D(sigma_T) \/ d_c - n_1$. The first term is the damage rate at the end of the dwell over the mean damage rate of the dwell. A dwell that has hardly relaxed has a first term near one, and faster creep adds damage. A dwell that has relaxed far has a small first term, and if $n_1 > 0$ faster creep removes damage. The turning point is where the damage rate at the end of the dwell has fallen to the fraction $n_1$ of its mean. Theorem 15 proves that there is exactly one such point, and its Eq. (14) is this condition written in the relaxation ratio.

**Check.** For the full creep law of the study the identity, with the damage accumulated between the shelves in place of $d_c$, agrees with finite differences to 4 parts in a million.

## Theorem 14: the master curve

**Statement.** Let $f = A sigma^n$ with $A > 0$ and $n > 1$, let $E$, $Z$, $sigma_0$, $T$, $C$ be positive with $Z$ constant, and let the ductility be Eq. (5) without shelves. Define (Eq. (12))

::: equation
dot(epsilon)_"ref" = (Z sigma_0)/(E T), quad d_"ref" = (Z sigma_0 \/ E)/(epsilon_f (dot(epsilon)_"ref", sigma_0))
:::

Then (Eq. (13)), with $q = 1 + m_1 - n n_1$,

::: equation
d_c = d_"ref" Phi(x), quad Phi(x) = ((x^(1-n) - 1)/(n - 1))^(-n_1) integral_x^1 s^(q-1) dif s, quad x = sigma_T / sigma_0
:::

$Z sigma_0 \/ E$ is the creep strain that follow-up would supply if the stress relaxed to zero. The reference rate is that strain spread evenly over the dwell, and the reference damage is that strain over the ductility at that rate and at the start stress. Neither contains $A$ or $n$.

**Proof, step by step.**

**Step 1.** *Start from the stress integral (Proposition 7, change of variable from time to stress):* $d_c = (Z \/ E) integral_(sigma_T)^(sigma_0) dif s \/ epsilon_f (f(s), s)$.

**Step 2.** *Insert the ductility along the path.* At the stress $s$ the creep rate is $A s^n$, so $epsilon_f = C (A s^n)^(n_1) s^(-m_1) = C A^(n_1) s^(n n_1 - m_1)$, and

::: equation
1/epsilon_f = (s^(m_1 - n n_1))/(C A^(n_1)) = (s^(q-1))/(C A^(n_1))
:::

This is where $q$ comes from: $q - 1$ is the exponent of stress in the reciprocal ductility along the path. Since $D = f \/ epsilon_f$ and $f$ carries $sigma^n$, the exponent of the damage rate is $p = n + q - 1$.

**Step 3.** *Scale the stress by its start value.* With $s = sigma_0 r$, $dif s = sigma_0 dif r$ and the limits become $x$ and 1:

::: equation
d_c = (Z sigma_0^q)/(E C A^(n_1)) integral_x^1 r^(q-1) dif r
:::

The integral can be done: it is $(1 - x^q) \/ q$, or $ln(1 \/ x)$ if $q = 0$. That is the paper's Eq. (8). The creep coefficient still appears, in $A^(n_1)$ and inside $x$.

**Step 4.** *Eliminate $A$ with the relaxation law.* Eq. (6) at $t = T$, divided by $sigma_0^(1-n)$, reads $x^(1-n) = 1 + (n - 1)(E A \/ Z) sigma_0^(n-1) T$. Solve for $A$, writing $X = (x^(1-n) - 1) \/ (n - 1)$:

::: equation
A = (X Z)/(E T sigma_0^(n-1)) = X dot(epsilon)_"ref" sigma_0^(-n)
:::

So $X = A sigma_0^n T \/ (Z sigma_0 \/ E)$: the creep strain that the start-of-dwell rate would give in the whole dwell, over the follow-up strain. This step turns the creep coefficient into the relaxation ratio; it is the only place where the Norton closed form is needed.

**Step 5.** *Substitute.* $A^(n_1) = X^(n_1) dot(epsilon)_"ref"^(n_1) sigma_0^(-n n_1)$, and the powers of $sigma_0$ collect as $sigma_0^(q + n n_1) = sigma_0^(1 + m_1)$:

::: equation
d_c = (Z sigma_0)/E (sigma_0^(m_1))/(C dot(epsilon)_"ref"^(n_1)) X^(-n_1) integral_x^1 r^(q-1) dif r
:::

**Step 6.** *Recognise the reference damage.* $epsilon_f (dot(epsilon)_"ref", sigma_0) = C dot(epsilon)_"ref"^(n_1) sigma_0^(-m_1)$, so the first two factors are $d_"ref"$ and the rest is $Phi(x)$.

**Check it with numbers.** For $n_1 = m_1 = 0$: $q = 1$ and $Phi(x) = 1 - x$, so $d_c = Z (sigma_0 - sigma_T) \/ (E epsilon_f)$, the lower-shelf estimate. For $n = 8.2$, $n_1 = 0.28$, $m_1 = 0$: $q = 1 - 8.2 times 0.28 = -1.296$ and $Phi(x) = X^(-0.28) (x^(-1.296) - 1) \/ 1.296$ with $X = (x^(-7.2) - 1) \/ 7.2$. This arithmetic was done for this guide:

| $x$ | 0.9 | 0.8 | 0.6 | 0.454 | 0.3 |
|---|---|---|---|---|---|
| $Phi(x)$ | 0.189 | 0.305 | 0.453 | 0.487 | 0.445 |
| $1 - x$ | 0.1 | 0.2 | 0.4 | 0.546 | 0.7 |

The curve is above the line $1 - x$ for $x$ above 0.52 and below it for smaller $x$. The line is the damage with a constant ductility equal to the reference ductility. A dwell that relaxes little creeps more slowly than the reference rate throughout (its start rate is $X dot(epsilon)_"ref"$, and $X < 1$ for $x$ above 0.75 here), so its ductility is below the reference ductility and its damage above the line. A dwell that relaxes far does most of its straining early, at rates far above the reference rate. In the study the solver results for 81 Norton dwells lie on the curve to within 0.3 parts in $10^9$.

::: figure master_curve
The paper's Figure 1: the master curve for n = 8.2, n₁ = 0.28, m₁ = 0. Open circles are solver results for Norton creep, which the theorem covers; grey points are the full creep law with primary creep and a shelved ductility, which it does not.
:::

**What each hypothesis does.** Constant $Z$ is used in step 1; with $Z(t)$ there is no stress integral. Norton creep is used in steps 2 and 4. The absence of shelves is used in step 2. No primary load: Proposition 7 needs $f(0) = 0$. **Limits.** With primary creep the points do not lie on the curve. In the study all of them lie below it (the highest at 0.401 of the reference damage, against the peak of 0.487); that is an observation, and no theorem says it must be so. The theorem gives the calculated damage of the model; it is not a statement about measured damage.

## Theorem 15: the worst-case relaxation ratio and the bound

**Statement.** Let $n > 1$, $0 < n_1 < 1$ and $m_1 >= 0$.

(i) The equation (Eq. (14))

::: equation
x^q (1 - x^(n-1)) = n_1 (n - 1) integral_x^1 s^(q-1) dif s
:::

has exactly one solution $x^*$ in $(0, 1)$, and it depends only on $n$, $n_1$ and $m_1$.

(ii) For all positive $E$, $Z$, $sigma_0$, $T$, $C$: as a function of $A$, the damage of the dwell increases strictly up to one value $A^*$ and decreases strictly beyond it, and $A$ gives the most damage exactly when $sigma_T = x^* sigma_0$.

(iii) Hence (Eq. (15)) $d_c <= kappa d_"ref"$ with $kappa = Phi(x^*)$, for every creep coefficient, with equality exactly when $sigma_T = x^* sigma_0$.

(iv) More generally, if $0 < n_1 < 1 + m_1$, then for each $A$ the derivative of the damage with respect to $A$ is negative for every long enough dwell.

**Proof, step by step.**

**Step 1.** *A dimensionless clock.* Let $k = (n - 1)(E \/ Z) sigma_0^(n-1)$, so that $S(u) = sigma_0 (1 + k u)^(-1\/(n-1))$, and let $y = 1 + k A T$. Then $x = y^(-1\/(n-1))$, that is $y = x^(1-n)$. As $A$ runs from 0 to infinity, $y$ rises from 1 to infinity and $x$ falls from 1 to 0. Working in $y$ makes the integrand a pure power.

**Step 2.** *The damage in terms of $y$ (change of variable).* In Eq. (10) put $s = 1 + k u$, so $dif u = dif s \/ k$ and $S^p = sigma_0^p s^(-b)$ with $b = p \/ (n - 1)$:

::: equation
d_c = K A^(-n_1) J(y), quad J(y) = integral_1^y s^(-b) dif s, quad K = (sigma_0^p)/(k C) > 0
:::

**Step 3.** *Differentiate in $A$ (product rule and chain rule).* $partial y \/ partial A = k T$ and $J'(y) = y^(-b)$, so

::: equation
(partial d_c)/(partial A) = K [-n_1 A^(-n_1 - 1) J(y) + A^(-n_1) k T y^(-b)] = K A^(-n_1 - 1) g(y), quad g(y) = (y - 1) y^(-b) - n_1 J(y)
:::

using $k A T = y - 1$. The factor $K A^(-n_1 - 1)$ is positive, so the derivative has the sign of $g(y)$. This is Eq. (11) again: the first term of $g$ is the end-of-dwell term and the second the ductility term.

**Step 4.** *The shape of $g$: where it rises and falls.* $g(1) = 0$, since both terms vanish. Differentiating,

::: equation
g'(y) = y^(-b) - b (y - 1) y^(-b-1) - n_1 y^(-b) \ = y^(-b-1) [(1 - n_1) y - b (y - 1)] = y^(-b-1) [(1 - n_1) - c (y - 1)]
:::

with $c = b - 1 + n_1$. Inserting $b = (n (1 - n_1) + m_1) \/ (n - 1)$ gives $c = (1 + m_1 - n_1) \/ (n - 1)$. Under the hypotheses $1 - n_1 > 0$ and $c > 0$, so the bracket is positive for $y < y_m$ and negative for $y > y_m$, where $y_m = 1 + (1 - n_1) \/ c$. So $g$ rises strictly from zero on $[1, y_m]$, and is positive there, and falls strictly afterwards.

**Step 5.** *The sign of $g$ far along.* A second form of $g$ is needed. For a power, $(1 - b) J(y) = y^(1-b) - 1$, so $(y - 1) y^(-b) = y^(1-b) - y^(-b) = (1 - b) J(y) + 1 - y^(-b)$ and

::: equation
g(y) = 1 - y^(-b) - c J(y)
:::

Here $b > 0$. If $b <= 1$, then $J(y) >= ln y$, which grows without limit, and $g(y) -> -oo$. If $b > 1$, then $J(y) -> 1 \/ (b - 1)$ and $g(y) -> 1 - c \/ (b - 1) = -n_1 \/ (b - 1) < 0$. Either way $g$ ends negative.

**Step 6.** *Exactly one zero.* On $(1, y_m]$, $g > 0$. On $[y_m, oo)$, $g$ is continuous, strictly decreasing, positive at $y_m$ and negative far along, so it has exactly one zero $y^*$ (the intermediate value theorem gives one; strict decrease forbids two). Before $y^*$ the derivative of the damage is positive and after it negative. So the damage rises strictly up to $A^*$, defined by $1 + k A^* T = y^*$, and falls strictly beyond. Since $g$ contains only $b$, $c$ and $n_1$, the root $y^*$ depends only on the exponents, and so does $x^* = (y^*)^(-1\/(n-1))$. That proves (ii).

**Step 7.** *Back to the relaxation ratio.* With $y = x^(1-n)$: $y^(-b) = x^p$, so $(y - 1) y^(-b) = (x^(1-n) - 1) x^p = x^(p-n+1) (1 - x^(n-1)) = x^q (1 - x^(n-1))$, because $p - n + 1 = q$. In $J$ substitute $s = r^(1-n)$: $s^(-b) = r^p$, $dif s = -(n - 1) r^(-n) dif r$, and the limits 1 and $y$ become 1 and $x$, so $J(y) = (n - 1) integral_x^1 r^(p-n) dif r = (n - 1) integral_x^1 r^(q-1) dif r$. Hence $g(y) = 0$ is Eq. (14), and its solution is unique because $y^*$ is. That proves (i).

**Step 8.** *The bound.* By Theorem 14, $d_c = d_"ref" Phi(x)$ and $d_"ref"$ does not contain $A$. As $A$ varies, $x$ covers $(0, 1)$, and the damage is largest exactly at $x = x^*$. So $Phi(x) <= Phi(x^*) = kappa$ on $(0, 1)$, which is (iii).

For (iv), only $c > 0$ is assumed, and step 5 with one more case ($b <= 0$, where $y^(-b) >= 1$ and so $g < 0$ for all $y > 1$) shows that $g(y) < 0$ for large $y$; $y = 1 + k A T$ grows with $T$.

**Check it with numbers.** For $n = 8.2$, $n_1 = 0.28$, $m_1 = 0$ (arithmetic done for this guide): $p = 8.2 times 0.72 = 5.904$, $q = -1.296$, $b = 5.904 \/ 7.2 = 0.82$, $c = 0.72 \/ 7.2 = 0.1$, $y_m = 1 + 0.72 \/ 0.1 = 8.2$. So the sensitivity $g$ peaks when the stress has relaxed to $8.2^(-1\/7.2) = 0.75$ of its start value and changes sign at $y^* approx 295$, that is $x^* = 295^(-1\/7.2) = 0.454$. Eq. (14) at $x = 0.454$, with $integral_x^1 s^(q-1) dif s = (x^q - 1) \/ 1.296$: $x^q = 0.454^(-1.296) = 2.783$ and $x^(n-1) = 0.454^(7.2) = 0.003$, so the left side is $2.783 times 0.997 = 2.774$ and the right side is $0.28 times 7.2 times 1.783 \/ 1.296 = 2.774$. Then $X = (0.454^(-7.2) - 1) \/ 7.2 = 40.8$, $X^(-0.28) = 0.354$, the integral is $1.376$, and $kappa = 0.354 times 1.376 = 0.487$. The maximum is flat: $Phi$ is within 10 % of $kappa$ for $x$ between 0.288 and 0.629. For the published stress-modified ductility exponents of cast BQ ($n_1 = 0.84$, $m_1 = 4.3$) with the creep exponent of the study, 8.2, the paper gives $x^* = 0.94$: there, the worst creep law is one that relaxes the stress by only 6 %. (The numbers for Theorem 17 below use the cast's own creep exponent, 6.1, for which the stored results give 0.93.)

**What each hypothesis does.**

- $n_1 > 0$ creates the competition. If $n_1 <= 0$ there is no ductility term, and the fastest creep law is always the worst case (Proposition 13(iv)).
- $n_1 < 1$ makes $g$ start upwards, $g'(1) = 1 - n_1 > 0$, so that a little relaxation always adds damage. The formula of step 4 shows what happens otherwise: if $n_1 >= 1$ and $c > 0$, the bracket is negative for every $y > 1$, $g$ is negative, and the damage falls with $A$ throughout. This is a reading of the paper's formula; the paper states no result for that case.
- $m_1 >= 0$, with $n_1 < 1$, gives $b > 0$ and $c > 0$. Part (iv) keeps a weaker conclusion when only $c > 0$.
- Norton creep with $n > 1$ and a constant $Z$ are inherited from Theorem 14 and Eq. (10).

Under these hypotheses $p > 0$, so the condition of Theorem 8 holds as well: whenever Theorem 15 applies, a larger $Z$ is the conservative choice.

**Limits.** The theorem is about Norton creep without shelves. With the full creep law the worst creep rate of the band gave at most 1 % more damage than the fastest for $Z = 3$ and 13 % for $Z = 1$ with the base curve, because much of the damage accumulates on the lower shelf, where Proposition 13(ii) applies; 7 % with the published fit against strain rate; and a factor of up to 5.6 with the published stress-modified fit (1.5 when that fit is given shelves). Those are computed sizes, not theorems.

::: figure damage_against_creep_rate
The paper's Figure 2: damage per dwell against the factor on the creep rate, for the full creep law (which Theorem 15 does not cover). For Z = 3 the damage rises with creep rate across the band; for Z = 1 from 400 MPa it falls.
:::

## Corollary 16: shelves and the working bound

**Statement.** Let $f = A sigma^n$ with $n > 1$ and $Z$ constant, and let $d_c$ be the damage for the ductility of Eq. (5) *without* shelves.

(i) For the R5 form of the ductility, the damage of the dwell is at most $d_c$.

(ii) For constant shelves $epsilon_L$ and $epsilon_U$, the damage is at most $d_c + Z (sigma_0 - sigma_T) \/ (E epsilon_U)$, and at most $Z (sigma_0 - sigma_T) \/ (E epsilon_L)$.

(iii) Hence, if $0 < n_1 < 1$ and $m_1 >= 0$, for every creep coefficient (Eq. (16))

::: equation
d_c <= min((Z sigma_0)/(E epsilon_L), kappa d_"ref" + (Z sigma_0)/(E epsilon_U))
:::

(iv) If $epsilon_U > epsilon_L$, the second term is the smaller one exactly when (Eq. (17))

::: equation
rho = (epsilon_f (dot(epsilon)_"ref", sigma_0))/epsilon_L > kappa/(1 - epsilon_L \/ epsilon_U)
:::

**Proof, step by step.** Write $P$ for the unshelved ductility along the dwell. The stress history is Eq. (6) whatever the ductility, so only the integrand of the damage changes.

1. *(i): a larger ductility gives a smaller damage rate.* The R5 form is $max(P, ...) >= P$, so its damage rate is at most $f \/ P$ at every instant. Integrate.
2. *(ii), first bound.* The shelved ductility is at least $epsilon_L$, so the damage is at most the creep strain of the dwell over $epsilon_L$, and the creep strain is $Z (sigma_0 - sigma_T) \/ E$.
3. *(ii), second bound.* The shelved ductility is at least $min(epsilon_U, P)$, so its reciprocal is at most $max(1 \/ epsilon_U, 1 \/ P) <= 1 \/ epsilon_U + 1 \/ P$. Integrating the creep rate times this gives the creep strain over $epsilon_U$ plus $d_c$. Replacing a maximum of two positive numbers by their sum is the one crude step, and it is why the bound carries the extra upper-shelf term.
4. *(iii).* Use $sigma_T >= 0$ in both bounds and $d_c <= kappa d_"ref"$ from Theorem 15.
5. *(iv).* By Eq. (12), $d_"ref" = Z sigma_0 \/ (E rho epsilon_L)$. Dividing both terms of Eq. (16) by $Z sigma_0 \/ (E epsilon_L)$ gives 1 and $kappa \/ rho + epsilon_L \/ epsilon_U$; the second is smaller exactly when Eq. (17) holds.

**Check it with numbers.** Take $Z = 3$, $sigma_0 = 300$ MPa, $T = 1500$ h and the base ductility curve (lower shelf 2.3 % below $3 times 10^(-9)$ per second, then rising with $n_1 = 0.28$ to 40 %). The arithmetic is done here; the results in bold are the paper's.

- Follow-up strain: $Z sigma_0 \/ overline(E) = 3 times 300 \/ 184 600 = 0.4875$ %.
- Reference rate: 0.4875 % in 1500 h ($5.4 times 10^6$ s) is $9.0 times 10^(-10)$ per second.
- Reference ductility: $2.3 "%" times (9.0 times 10^(-10) \/ 3 times 10^(-9))^(0.28) = 2.3 "%" times 0.714 = 1.64$ %.
- $d_"ref" = 0.4875 \/ 1.64 = 0.297$, and $kappa d_"ref" = 0.487 times 0.297 = 0.145$.
- Upper-shelf term: $0.4875 \/ 40 = 0.012$. Second term of Eq. (16): **0.157**.
- First term (lower-shelf estimate): $0.4875 \/ 2.3 =$ **0.212**.

The bound is 0.157, which is 26 % below the lower-shelf estimate. The computed damage of this dwell is 0.0719 with the mean creep law and at most 0.0769 over creep rates from 0.01 to 1000 times the mean; with no relaxation it is 0.800. Condition (17): $rho = 0.71$ against $0.487 \/ (1 - 2.3 \/ 40) = 0.52$, so the second term is the smaller. The dwell length enters through the reference rate, and $rho$ falls to 0.52 at about 4 800 h, beyond which the bound is the lower-shelf estimate and nothing is gained.

One point needs care. The reference ductility, 1.64 %, is below the lower shelf of 2.3 %. That is not an error: $d_"ref"$ in Eq. (16) uses the power law without shelves, extended below the lower shelf, and steps 1 to 3 are what make that legitimate. It does mean that $d_"ref"$ is not a damage that any dwell could have with the shelved curve, and $rho$ can be less than one.

**What each hypothesis does, and limits.** The bound inherits Norton creep from Theorem 15; with the full creep law it held in all 594 cases of the study (the closest at 0.91 of the bound), which is an observation. Because a larger ductility can only lower the damage, the curve used may be any lower envelope of the ductility data of the form of Eq. (5) with shelves. The bound is not tight: at $Z = 3$ and 1500 h it is 2.0 to 5.1 times the damage with the mean creep law, since it covers every creep rate. It is useful only for short dwells and large follow-up strains.

## Theorem 17: a mean stress that does not relax

**Setting.** Let the stress be a deviator of fixed direction, whose equivalent stress $sigma$ relaxes as before, plus a mean stress with one part proportional to $sigma$ and one part $sigma_h >= 0$ that is held. Multiaxial ductility factors of the exponential kind are $exp[alpha (1 - sigma_1 \/ sigma) + beta (1\/2 - 3 sigma_m \/ (2 sigma))]$. Along such a dwell $sigma_1 \/ sigma$ and $sigma_m \/ sigma$ are each a constant plus $sigma_h \/ sigma$, so the factor is a constant times $exp(-lambda sigma_h \/ sigma)$ with $lambda = alpha + 3 beta \/ 2$. With the constant taken into $C$ (Eq. (18)),

::: equation
epsilon_f = C dot(epsilon)_c^(n_1) sigma^(-m_1) exp(-a sigma_0 / sigma), quad a = (lambda sigma_h)/sigma_0
:::

The new factor falls as the stress relaxes: the ratio of mean to equivalent stress rises through the dwell.

**Statement.** Let $f = A sigma^n$, $n > 1$, $Z$ constant, and the ductility be Eq. (18) with $a >= 0$.

(i) The damage is (Eq. (19)), with $d_"ref"$ evaluated with the ductility of Eq. (18),

::: equation
d_c = d_"ref" Phi_a (x), quad Phi_a (x) = ((x^(1-n) - 1)/(n - 1))^(-n_1) integral_x^1 s^(q-1) e^(a (1\/s - 1)) dif s
:::

(ii) If $n_1 < 1$ and $a >= 1 + m_1 - n_1$, the damage is strictly increasing in $A$ on $(0, oo)$.

(iii) If $n_1 <= 1$ and $a > 0$, the damage is unbounded in $A$. No bound of the form of Eq. (15) holds.

**Proof of (i).** The stress history is unchanged. At the stress $s$, $1 \/ epsilon_f = s^(q-1) e^(a sigma_0 \/ s) \/ (C A^(n_1))$. Steps 1 to 3 of the proof of Theorem 14 give $d_c = (Z sigma_0^q \/ (E C A^(n_1))) J(x)$ with $J(x) = integral_x^1 r^(q-1) e^(a\/r) dif r$. Write $e^(a\/r) = e^a e^(a (1\/r - 1))$. The constant $e^a$ joins the reference damage, because the ductility of Eq. (18) at the reference rate and the start stress is $C dot(epsilon)_"ref"^(n_1) sigma_0^(-m_1) e^(-a)$. Steps 4 to 6 are unchanged.

**Proof of (ii), step by step.**

**Step 1.** *Set up.* $d_c = K A^(-n_1) J(x)$ with $K = Z sigma_0^q \/ (E C) > 0$, and $x$ falls from 1 towards 0 as $A$ grows.

**Step 2.** *The derivative of $x$ in $A$.* Differentiate $x^(1-n) = 1 + k A T$, with $k$ as in the proof of Theorem 15: $(1 - n) x^(-n) partial x \/ partial A = k T = (x^(1-n) - 1) \/ A$, so $partial x \/ partial A = -x (1 - x^(n-1)) \/ ((n - 1) A)$.

**Step 3.** *The derivative of the damage (product rule, chain rule).* With $J'(x) = -x^(q-1) e^(a\/x)$,

::: equation
(partial d_c)/(partial A) = (K A^(-n_1 - 1))/(n - 1) g(x), quad g(x) = x^q e^(a\/x) (1 - x^(n-1)) - n_1 (n - 1) J(x)
:::

**Step 4.** *Differentiate $g$.* $g(1) = 0$. The first term gives $e^(a\/x) [q x^(q-1) (1 - x^(n-1)) - a x^(q-2) (1 - x^(n-1)) - (n - 1) x^(q+n-2)]$ and the second gives $+ n_1 (n - 1) x^(q-1) e^(a\/x)$. Take out $x^(q-2) e^(a\/x)$, split $n_1 (n - 1) x$ as $n_1 (n - 1) x (1 - x^(n-1)) + n_1 (n - 1) x^n$, and use $q + n_1 (n - 1) = 1 + m_1 - n_1$:

::: equation
g'(x) = x^(q-2) e^(a\/x) h(x), quad h(x) = (1 - x^(n-1)) [(1 + m_1 - n_1) x - a] - (n - 1)(1 - n_1) x^n
:::

**Step 5.** *The sign of $h$ on $(0, 1)$.* $1 - x^(n-1) > 0$. The square bracket is not positive: if $1 + m_1 - n_1 > 0$ it is below $(1 + m_1 - n_1) - a <= 0$ because $x < 1$; otherwise both of its terms are at most zero. The last term is negative because $n > 1$ and $n_1 < 1$. So $h < 0$.

**Step 6.** *Conclude.* $g' < 0$ on $(0, 1)$ and $g(1) = 0$, so $g > 0$ on $(0, 1)$: going down from $x = 1$, a function with negative slope rises. The derivative of the damage in $A$ is positive for every $A$.

For $a = 0$ the same $h$ recovers Theorem 15: $h(x) \/ x$ falls from a positive value to a negative one, so $g'$ changes sign once. The algebra of step 4 was checked symbolically for this guide.

**Proof of (iii).** By (i), $d_c = (C A^(n_1))^(-1) integral_0^(A T) G(u) dif u$ with $G(u) = S(u)^p exp(a sigma_0 \/ S(u))$. As $u$ grows, $S(u)$ falls to zero, and $r^p e^(a sigma_0 \/ r) -> oo$ as $r -> 0$ because the exponential beats any power. So $G(u) -> oo$. Given a target $M > 0$, choose $U_0$ with $G >= 2 C M \/ T$ beyond it, and $A >= max(1, 2 U_0 \/ T)$. The second half of the range alone gives $integral_(A T \/ 2)^(A T) G >= (A T \/ 2)(2 C M \/ T) = A C M$, so $d_c >= A^(1 - n_1) M >= M$.

**Reading.** In Eq. (11), a held mean stress makes the damage rate at the end of the dwell grow as the stress relaxes, so the end-of-dwell term wins. The strain that a faster creep law adds is the most damaging strain of the dwell.

**Numbers.** The sensitivity $lambda$ is 3.94 with the constants that Spindler recommends for a rate-dependent ductility, 2.025 for a rate-independent one, and 1.5 for the factor of Rice and Tracey. For the base exponents part (ii) applies from $a = 1 + 0 - 0.28 = 0.72$; numerically the turning point is already gone from $a = 0.20$, a held mean stress of 5 % of the start stress. For the cast BQ exponents the proved value is 4.50 and the numerical one 3.10, a held mean stress of 0.79 of the start stress. With one third of the start stress held ($a = 1.31$) and the base exponents, the damage is 1.5 times $kappa d_"ref"$ at $x = 0.6$ and 3.2 times at $x = 0.4$.

::: figure constrained_curves
The paper's Figure 4: the curve of Eq. (19) for rising constraint ratios a. Left, the base ductility curve; right, the stress-modified exponents of cast BQ. Dashed: the peak κ without constraint.
:::

**What each hypothesis does, and limits.** $sigma_h$ is an input: where the components relax in proportion, $sigma_h = 0$ and Theorems 14 to 16 stand. The exponential factor was fitted to biaxial tests with mean stress at most two thirds of the equivalent stress, and part (iii) uses it far beyond that; it shows that the bound cannot be relied on, and it does not predict unlimited damage. Where a lower shelf applies to the multiaxial ductility itself, the first term of Eq. (16) still holds. The stress dependence of the ductility is taken at the equivalent stress; public notes say that R5 takes it at the maximum principal stress, and for that convention there is only a numerical trial. Between $a = 0$ and the proved value the picture is numerical. A mean stress that relaxes in part, which is what a structure would give, is not modelled.

## Supporting results

These twelve results (Section 2.3 and Appendix A of the paper) are the rules that assessments already use, written with exact conditions, and the tools for the theorems above. Each proof is a comparison argument or a change of variable.

**A larger $Z$ is the conservative choice (Theorem 4, Corollary 5, Theorem 8).** For constant $Z_1 <= Z_2$, $f$ non-decreasing with $f(0) = 0$: $sigma_1 <= sigma_2$ throughout, and $integral_0^T h(sigma_1) dif t <= integral_0^T h(sigma_2) dif t$ for every non-decreasing $h$. With $h = f$ this is the creep strain; with $h = D$ it is the damage, *provided the damage rate does not fall with stress*. For Norton creep and Eq. (5), $D = (A^(1-n_1) \/ C) sigma^p$, so the condition is $p >= 0$, that is $n_1 <= 1 + m_1 \/ n$, and it survives both shelved forms because minima and maxima of non-decreasing functions are non-decreasing. It is sharp: if $p < 0$ the damage is strictly decreasing in $Z$. *Proof idea:* the comparison lemma, as shown above, then integrate an ordered integrand. With $m_1 >= 0$, any $n_1 <= 1$ satisfies the condition.

**Neglecting relaxation is a bound (Corollary 5).** Every such integral is at most $T h(sigma_0)$. *Proof idea:* the stress never exceeds $sigma_0$ (Proposition 3(ii), comparison with a constant), and $h$ is non-decreasing.

**A varying $Z$, and a bounding cycle (Corollary 5, Theorem 9).** A factor that varies between $Z_"lo"$ and $Z_"hi"$ gives a stress and integrals between those of the two constant factors. $N$ dwells with factors, start stresses and lengths at most $overline(Z)$, $overline(sigma)$, $overline(T)$ do at most $N$ times the damage of the one dwell with those three values. *Proof idea:* Theorem 4 orders each dwell against the envelope; a non-negative integrand over a longer time can only add.

**Primary load (Theorem 6).** The stress stays in $[sigma_"ss", sigma_0]$; the creep strain is $f(sigma_"ss") t + (Z_s \/ E)(sigma_0 - sigma(t))$, forward creep plus the strain of relaxation; stress, strain and (if $D$ is non-decreasing) damage are non-decreasing in $Z_s$. Relaxing as if there were no primary load and then holding at $sigma_"ss"$ under-estimates all three. *Proof idea:* the dwell with a primary load is a dwell for the law $f - f(sigma_"ss")$, so the same comparisons apply; the strain formula is the change of variable.

**Strain hardening (Theorem 10).** If $F(sigma, e)$ is non-decreasing in stress and non-increasing in strain, a larger $Z$ gives a larger creep strain and a higher stress. The damage is non-decreasing in $Z$ if the ductility does not depend on strain rate, or if the hardening is separable, $F = a(sigma) \/ c(e)$ with $a' \/ a$ and $c' \/ c$ non-increasing (power laws qualify). *Proof idea:* comparison applied to the strains, then to the stresses, then, for the separable case, to the reciprocal of the creep rate, which stays finite at the start of restarted primary creep. A counterexample in exact arithmetic shows that the damage conclusion fails for a general hardening law: with $Z = 1$, 2 and no relaxation the damage is 0.4, 0.3 and 0.25, because the dwell with the higher stress uses up its creep capacity sooner.

**Damage grows at most in proportion to $Z$ (Theorem 11).** For constant $Z_1 <= Z_2$, no primary load and no hardening, $d_c (Z_2) \/ Z_2 <= d_c (Z_1) \/ Z_1$, whatever the ductility. *Proof idea:* by Eq. (7), $d_c \/ Z = (1 \/ E) integral_(sigma_T)^(sigma_0) dif s \/ epsilon_f$, and the larger $Z$ has the higher $sigma_T$, so a shorter range of integration. With primary creep restarted the result can fail; the numerical study shows by how much.

**The two definitions of $Z$ (Proposition 12, Eq. (9)).** With a primary load, the factor defined on the whole creep strain, $Z_"tot" (t) = E epsilon_c (t) \/ (sigma_0 - sigma(t))$, and the factor $Z_s$ of Eq. (2) are related by

::: equation
Z_"tot" (t) = Z_s + (E f(sigma_"ss") t)/(sigma_0 - sigma(t)) >= Z_s + (E f(sigma_"ss") t)/(sigma_0 - sigma_"ss")
:::

*Proof idea:* multiply the strain formula of Theorem 6 by $E \/ (sigma_0 - sigma(t))$. Using a value of $Z_"tot"$ where $Z_s$ is meant over-estimates the damage; the opposite mistake under-estimates it.

## What the published tests do and do not test

**The relaxation model.** With the public mean creep law and nothing fitted, the model reproduces 17 of 18 published relaxation tests on Type 316H within 16 MPa: tests at fixed strain ($Z = 1$) and tests in series with springs, with measured follow-up factors up to 23. It misses one low-stress test by 22 MPa, so it is not validated at low stress. Most of the measured relaxation is primary creep, so the theorems that assume Norton creep describe these tests in form only.

**The damage results.** Not tested. Twenty-six published creep-fatigue tests on cast BQ can be placed on the axes of the master curve, but their damage is calculated, not measured, and their collapse onto one band could not have failed (the division by the reference damage cancels the start stress, the follow-up factor and the modulus exactly). The damage implied by cycles to failure scatters too widely to confirm or refute a curve. No experiment was found that varies the creep rate alone and measures the damage of a dwell. The measured relaxation ratios of the 18 relaxation tests lie between 0.41 and 0.89, which straddles the worst-case ratio of the base data, so dwells of this kind are where the answer matters.

**The supporting rules.** Published tests support the direction of each (the stress stays higher with more follow-up; the creep strain is $Z$ times the stress drop over the modulus). No test was found that measures damage per dwell against $Z$ with everything else fixed.

### The kind of evidence behind each statement

| Statement | Evidence |
|---|---|
| Master curve, worst-case ratio, bound (Theorems 14, 15; Corollary 16), for Norton creep | Proved on paper and machine-checked |
| The same for the full creep law with primary creep | Numerical observation over the cases run; no theorem |
| Held mean stress: sufficient constraint $1 + m_1 - n_1$, loss of the bound (Theorem 17) | Proved and machine-checked |
| Critical constraint (0.20 and 3.10) | Numerical |
| Supporting rules and their conditions (Lemma 1 to Proposition 12) | Proved and machine-checked |
| Sizes: 1 %, 13 %, factor 5.6; bound 2.0 to 5.1 times the mean-law damage | Computed with public data; ductility curve read by eye from a plot |
| Relaxation model against tests | Comparison with published tests, nothing fitted |
| Damage results against tests | No test found |
| "New" | Not found in the literature reviewed; R5 and its supporting reports were not consulted |

### What the paper does not show

- Nothing about measured damage: every damage in the paper is calculated with ductility exhaustion.
- No theorem for the creep law that assessments use (primary creep with strain hardening) together with a rate-dependent ductility, nor for a primary load together with strain hardening.
- No calculation of $Z$ or of the start-of-dwell stress; both are inputs. The stress is a scalar at one point, in a tensile dwell at one temperature.
- No statement about what R5 prescribes: whether its current revision defines $Z_s$ through Eq. (2), which ductility constants are used, and whether mean or bounding creep data are prescribed for the relaxation calculation could not be checked from public sources.
- The numbers show the size of effects in a model with public mean data, and are not an assessment.

### Notation

| Symbol | Meaning |
|---|---|
| $sigma(t)$, $sigma_0$, $sigma_T$ | Stress in the dwell, at its start, at its end |
| $x = sigma_T \/ sigma_0$, $x^*$ | Relaxation ratio; its worst-case value |
| $T$ | Dwell length |
| $E$, $overline(E)$ | Modulus; $3 E \/ (2 (1 + nu))$ for a multiaxial state |
| $Z$, $Z_s$, $Z_"tot"$ | Follow-up factor; with the steady-state strain subtracted; on the whole creep strain |
| $f(sigma)$, $A$, $n$ | Creep law; Norton coefficient and exponent |
| $F(sigma, e)$, $epsilon_0$ | Hardening creep law; creep strain carried in |
| $sigma_"ss"$ | Stress sustained by the primary load |
| $epsilon_f$, $C$, $n_1$, $m_1$ | Ductility; its coefficient, rate exponent, stress exponent |
| $epsilon_L$, $epsilon_U$ | Lower and upper shelf of the ductility |
| $D(sigma)$, $d_c$ | Damage rate $f \/ epsilon_f$; creep damage of the dwell |
| $p = n (1 - n_1) + m_1$ | Exponent of stress in the damage rate |
| $q = 1 + m_1 - n n_1$ | $q - 1$ is the exponent of stress in $1 \/ epsilon_f$ along the dwell; $p = n + q - 1$ |
| $S(u)$, $u = A t$ | Stress on the creep clock |
| $dot(epsilon)_"ref"$, $d_"ref"$ | Reference strain rate $Z sigma_0 \/ (E T)$; reference damage |
| $Phi(x)$, $kappa$ | Master curve; its peak $Phi(x^*)$ |
| $rho$ | Reference ductility over the lower shelf |
| $k$, $y$, $b$, $c$, $J$, $g$, $h$ | Auxiliary quantities of the proofs of Theorems 15 and 17 |
| $sigma_h$, $lambda$, $a$ | Held mean stress; sensitivity of the multiaxial factor; $a = lambda sigma_h \/ sigma_0$ |
| $D^+$ | Right derivative |
