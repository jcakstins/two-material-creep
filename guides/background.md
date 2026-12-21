title: Background for the four papers
subtitle: Stress redistribution, elastic follow-up, creep damage and carburisation: a refresher in textbook order, with the literature
date: Guide, 19 December 2026
byline: A companion to the papers by **Janis Cakstins**
status: A refresher of the established mechanics and literature behind the series *Machine-checked creep mechanics*. Nothing here is new. Written by Claude, an AI model made by Anthropic, at the author's request, from the public sources listed at the end and the author's thesis. R5, R6 and R66 were not consulted.
---

## How to use this, and nomenclature

The four papers assume a working knowledge of five topics: how stress redistributes in a creeping structure, elastic follow-up, creep damage by ductility exhaustion, multiaxial ductility, and what carburisation does to Type 316H. This guide goes through each in the order a textbook would, derives the equations the papers start from, and says who established what. Section 8 then maps each topic to the paper that uses it and states in one line what that paper adds. The guides to the individual parts take over from there and walk through the proofs.

Sections 1.1 and 1.2 list every symbol and term used. Where an equation is derived, the derivation starts from equilibrium, compatibility and the material law and shows each step.

Sections 2, 5, 6 and 7 follow the literature review of your thesis (Chapter 2) closely, and say so where they do.

### Symbols

A dot over a symbol is a rate, $dot(x) = dif x \/ dif t$. A star marks a steady-state value. A bar marks a von Mises (equivalent) quantity. The subscript $i$ numbers the bars or slices of a section, 1 and 2 where there are two. Stresses are in MPa, strains are pure numbers (or per cent), time is in hours.

**Loads and geometry**

| Symbol | Meaning |
|---|---|
| $P$ | Mean stress on a section made of bars: the load divided by the total area |
| $phi_i$ | Area share of bar $i$: its area divided by the total area, so the shares add to one |
| $p$ | Internal pressure of a cylinder (Section 3). In Section 6 the same letter is one of Spindler's constants |
| $r$, $r_i$, $r_e$ | Radius; bore radius and outer radius of a cylinder |
| $u$ | Radial displacement of a point of the cylinder wall |
| $l$, $k$ | Length of a creeping region; stiffness of the structure around it, as stress per unit extension |

**Stress**

| Symbol | Meaning |
|---|---|
| $sigma$ | Stress in a uniaxial problem |
| $sigma_i$, $sigma_i^*$ | Stress in bar $i$; its steady-state value |
| $sigma_r$, $sigma_theta$, $sigma_z$ | Radial, hoop and axial stress |
| $sigma_1 >= sigma_2 >= sigma_3$ | Principal stresses, largest first |
| $sigma_h$ | Hydrostatic stress: the mean of the three principal stresses |
| $s_i$ | Deviatoric stress: $sigma_i - sigma_h$, the part of the stress that changes shape and not volume |
| $overline(sigma)$ | Von Mises equivalent stress |
| $sigma_0$, $sigma_T$ | Stress at the start and at the end of a dwell |
| $sigma_"ss"$ | The part of the stress sustained by a primary load, which cannot relax |
| $sigma_y$, $sigma_"ref"$ | Yield stress; reference stress |

**Strain**

| Symbol | Meaning |
|---|---|
| $epsilon$ | Total strain: elastic plus creep (plus any plastic or mismatch strain) |
| $epsilon_c$ | Creep strain. The papers write $c$, or $c_i$ for bar $i$ |
| $dot(epsilon)^*$ | Steady-state creep rate of a section |
| $dot(overline(epsilon))$ | Von Mises equivalent creep rate |
| $epsilon_f$ | Creep ductility: the creep strain at failure |
| $epsilon_U$, $epsilon_L$ | Upper-shelf and lower-shelf ductility |

**Material**

| Symbol | Meaning |
|---|---|
| $E$, $nu$ | Young's modulus; Poisson's ratio |
| $A$, $n$ | Norton coefficient and exponent, $dot(epsilon)_c = A sigma^n$ |
| $m$ | Time exponent of primary creep in the Bailey-Norton law |
| $f(sigma)$ | Any creep law: the creep rate as a function of stress |
| $kappa = A^(-1\/n)$ | Creep strength: the stress at which the creep rate is one unit. A stronger material has a larger $kappa$ |
| $rho$ | Strength ratio of layer to bulk, $kappa_L \/ kappa_B$ |
| $C$, $n_1$, $m_1$ | Constants of the rate- and stress-dependent ductility $epsilon_f = C dot(epsilon)^(n_1) sigma^(-m_1)$ |
| $p$, $q$ | Constants of Spindler's multiaxial ductility factor (Section 6 only) |

**Follow-up, time and damage**

| Symbol | Meaning |
|---|---|
| $Z$ | Elastic follow-up factor: creep strain gained divided by elastic strain released |
| $Z_s$ | Follow-up factor defined after the steady creep strain has been subtracted |
| $t$, $T$ | Time; duration of a dwell. In the ductility formula of Section 5 alone, $T_"K"$ is absolute temperature |
| $tau$ | Time constant of stress redistribution |
| $t_r$ | Time to rupture in a constant-stress test |
| $d_c$ | Creep damage of one dwell; failure at 1 |
| $D$, $dot(D)$ | Creep damage at a point, and its rate |
| MDF | Multiaxial ductility factor: multiaxial ductility divided by uniaxial ductility |

### Terms

- **Equilibrium, compatibility, material law.** The three ingredients of every derivation below. *Equilibrium*: the internal stresses balance the applied load. *Compatibility*: the parts of the structure still fit together after deforming, so bars joined at their ends have the same strain. *Material law*: how strain, or strain rate, follows from stress.
- **Statically determinate.** Equilibrium alone fixes the stresses (a single bar in tension). In an *indeterminate* structure it does not, and the stresses depend on the material laws; only then can creep redistribute stress.
- **Primary and secondary load.** A *primary* load must be balanced whatever the structure does (pressure, dead weight); the stress it causes cannot relax away. A *secondary* load comes from a constraint on deformation (thermal expansion, residual stress, a misfit between layers); creep strain can absorb it, so its stress relaxes.
- **Dwell.** A hold at temperature within a load cycle, during which creep occurs.
- **Steady state.** The stress field reached under a held load when redistribution is complete: stresses constant, all strain rates equal to creep rates.
- **Triaxiality.** $sigma_h \/ overline(sigma)$: how much of the stress state is "pulling apart" compared with "shearing". Uniaxial tension has 1/3.
- **Plane strain.** No variation of axial strain over the section; for a long cylinder, $epsilon_z$ is uniform and is taken as zero here.
- **Shelf.** A range of strain rate over which the ductility is constant.

Each derivation is set out as numbered steps, and each step uses exactly one of the three ingredients or one line of algebra.

## Creep deformation, briefly

### Uniaxial laws

The Bailey-Norton law gives creep strain under constant stress as

::: equation
epsilon_c = A sigma^n t^m
:::

with $m < 1$ for primary creep. Under varying stress it has to be turned into a rate law, and there are two ways. Differentiating at fixed stress gives **time hardening**, $dot(epsilon)_c = A m sigma^n t^(m - 1)$. Eliminating time in favour of accumulated strain gives **strain hardening**,

::: equation
dot(epsilon)_c = m A^(1\/m) sigma^(n\/m) epsilon_c^((m - 1)\/m)
:::

The elimination is one line: the first equation gives $t = (epsilon_c \/ (A sigma^n))^(1\/m)$, and putting that into the time-hardening rate $A m sigma^n t^(m - 1)$ gives the expression above.

Strain hardening is the one generally found to follow tests under changing stress, and it is what assessments use. With $m = 1$ both reduce to **Norton's law**, $dot(epsilon)_c = A sigma^n$, the secondary or minimum-rate law. For 316H around 550 °C the exponent is about 10; your thesis used $n = 10.18$.

Two points matter for the papers. First, much of their mathematics needs only that creep rate does not fall when stress rises, and is stated for any such law; Norton's law is brought in only where a closed form is wanted. Second, Part I has to treat strain hardening separately, because a relaxation dwell restarts or continues primary creep, and the "obvious" monotonicity results are not automatic for a hardening law.

### Multiaxial creep

Three definitions first, for principal stresses $sigma_1$, $sigma_2$, $sigma_3$:

::: equation
sigma_h = (sigma_1 + sigma_2 + sigma_3) / 3, quad s_i = sigma_i - sigma_h, quad overline(sigma) = sqrt(1 / 2 [(sigma_1 - sigma_2)^2 + (sigma_2 - sigma_3)^2 + (sigma_3 - sigma_1)^2])
:::

The von Mises stress is built to equal the applied stress in a tensile test: with $sigma_1 = sigma$ and the others zero, $overline(sigma) = sqrt((1\/2)(sigma^2 + 0 + sigma^2)) = sigma$.

The multiaxial creep law rests on three assumptions, taken over from plasticity (Levy-Mises; Odqvist for creep):

- creep does not change volume, $dot(epsilon)_1 + dot(epsilon)_2 + dot(epsilon)_3 = 0$;
- each principal creep rate is proportional to the corresponding deviatoric stress, $dot(epsilon)_i = lambda s_i$, with the same $lambda$ for all three (this satisfies the first assumption automatically, because the three $s_i$ add to zero);
- the size of the creep rate is given by the uniaxial law evaluated at the von Mises stress, $dot(overline(epsilon)) = f(overline(sigma))$.

**Finding the factor.** Apply the second assumption to a tensile test. There $sigma_h = sigma \/ 3$, so $s_1 = 2 sigma \/ 3$, and the axial creep rate is $f(sigma)$. Hence $lambda = 3 f(sigma) \/ (2 sigma)$. The third assumption carries this to any stress state by replacing $sigma$ with $overline(sigma)$:

::: equation
dot(epsilon)_i = 3 / 2 (dot(overline(epsilon))) / (overline(sigma)) s_i
:::

Since $s_1 = (2\/3)(sigma_1 - (sigma_2 + sigma_3) \/ 2)$, the same rule reads

::: equation
dot(epsilon)_1 = (dot(overline(epsilon))) / (overline(sigma)) (sigma_1 - (sigma_2 + sigma_3) / 2)
:::

and likewise for the other two directions, which is the form in your thesis and in Part IV.

Hydrostatic stress does not appear: it does not affect deformation. It does affect ductility (Section 6), and that asymmetry is the source of most of the multiaxial questions in Parts III and IV.

## Stress redistribution and the steady state

### The basic fact

Load a structure quickly and its stresses are the elastic ones (or elastic-plastic, if it yields). Hold the load at temperature and the stresses change, even though the load does not: highly stressed regions creep fastest, and compatibility with their neighbours makes them shed stress onto regions that creep more slowly. If the load is held, the stress field tends to a **steady state** (stationary state) in which stresses no longer change and all strain rates are creep rates. The steady state depends on the creep law and not on the elastic constants. The elastic constants set where redistribution starts and how long it takes.

A statically determinate structure, such as a uniform bar in tension, has nothing to redistribute. Everything in this series concerns the indeterminate case.

### Two bars in parallel

The simplest indeterminate structure, and the model of a carburised layer on its substrate throughout Parts II and III. Two bars are joined at their ends and pulled by a constant load. Bar $i$ has area share $phi_i$, modulus $E_i$ and Norton law $A_i sigma^n$. The unknowns are the two stresses and the common strain. The three ingredients are:

::: equation
underbrace(phi_1 sigma_1 + phi_2 sigma_2 = P, "equilibrium"), quad underbrace(epsilon = sigma_i / E_i + epsilon_(c, i), "compatibility: same strain in both"), quad underbrace(dot(epsilon)_(c, i) = A_i sigma_i^n, "material law")
:::

Equilibrium is written in area shares because the load is (area 1 × stress 1) + (area 2 × stress 2), and dividing by the total area turns areas into shares and the load into the mean stress $P$.

**Elastic start.** At the moment of loading there is no creep strain, so compatibility gives $sigma_i = E_i epsilon(0)$. Put this into equilibrium: $epsilon(0)(phi_1 E_1 + phi_2 E_2) = P$. Solving for the strain and putting it back,

::: equation
sigma_i (0) = (E_i P) / (phi_1 E_1 + phi_2 E_2)
:::

Stress is shared in proportion to modulus.

**Steady state.** In the steady state the stresses are constant, $dot(sigma)_i = 0$. Differentiate compatibility in time: $dot(epsilon) = dot(sigma)_i \/ E_i + A_i sigma_i^n = A_i sigma_i^n$. So both bars creep at the same rate; call it $dot(epsilon)^*$. Solve the material law for stress: $sigma_i^* = (dot(epsilon)^* \/ A_i)^(1\/n) = kappa_i (dot(epsilon)^*)^(1\/n)$, with the creep strength $kappa_i = A_i^(-1\/n)$. Put this into equilibrium: $(dot(epsilon)^*)^(1\/n) (phi_1 kappa_1 + phi_2 kappa_2) = P$. Hence

::: equation
sigma_i^* = (kappa_i P) / (phi_1 kappa_1 + phi_2 kappa_2), quad dot(epsilon)^* = (P / (phi_1 kappa_1 + phi_2 kappa_2))^n
:::

Stress is shared in proportion to creep strength, and the elastic constants have dropped out. Nothing in the argument used the number of bars, so for $N$ bars, or a graded layer cut into $N$ slices, the same formulas hold with $sum_j phi_j kappa_j$ in place of the two-term sum. The papers write $r$ for the common factor $P \/ sum_j phi_j kappa_j$, so that $sigma_i^* = r kappa_i$ and $dot(epsilon)^* = r^n$. This is the classical solution; your thesis took it from Hyde, Yehia and Sun (1996) and extended it to graded layers and to concentric cylinders.

**Reading the result.** The elastic split and the steady split agree only if $kappa_2 \/ kappa_1 = E_2 \/ E_1$; otherwise one bar starts above its steady stress and must shed. And the strength ratio is the $n$-th root of the creep-rate ratio: since $kappa = A^(-1\/n)$, a layer whose coefficient $A$ is 22 times smaller is only $22^(1\/10.18) = 1.35$ times as strong. With $n$ near 10, large ratios of creep rate are small ratios of stress.

**Worked example: how one test becomes a layer property.** The hollow specimen behind the layer creep factor in your thesis had 57 % of its area carburised and crept 6.4 times more slowly than uncarburised material at the same mean stress. Treat it as two bars, layer $L$ and bulk $B$, with $rho = kappa_L \/ kappa_B$. The steady-rate formula gives the rate relative to an all-bulk specimen as $(1 + phi_L (rho - 1))^(-n)$. Setting this to $1 \/ 6.4$ with $n = 10.18$: $1 + 0.57 (rho - 1) = 6.4^(1\/10.18) = 1.20$, so $rho = 1.35$, and the ratio of creep coefficients is $rho^n$, about 21. Your thesis quotes 22; the small difference from this back-calculation was not traced. The point is the chain: a factor of 6.4 measured on the whole specimen becomes a factor of about 22 in the layer's creep coefficient, which is a factor of only 1.35 in the stress the layer carries.

**How long redistribution takes.** This needs the equations before the steady state.

**Step 1.** Differentiate compatibility for each bar and equate the two expressions for the common strain rate: $dot(sigma)_1 \/ E_1 + A_1 sigma_1^n = dot(sigma)_2 \/ E_2 + A_2 sigma_2^n$.

**Step 2.** Differentiate equilibrium at constant load: $phi_1 dot(sigma)_1 + phi_2 dot(sigma)_2 = 0$. Whatever one bar sheds the other picks up.

**Step 3.** Let bar 2 sit a small amount $delta$ above its steady stress, $sigma_2 = sigma_2^* + delta$. By Step 2, $sigma_1 = sigma_1^* - (phi_2 \/ phi_1) delta$. For a small change of stress $Delta sigma$ the Norton rate changes by the fraction $n Delta sigma \/ sigma^*$, so $A_2 sigma_2^n approx dot(epsilon)^* (1 + n delta \/ sigma_2^*)$ and $A_1 sigma_1^n approx dot(epsilon)^* (1 - n (phi_2 \/ phi_1) delta \/ sigma_1^*)$.

**Step 4.** Substitute into Step 1 and collect the terms in $dot(delta)$ on the left and in $delta$ on the right:

::: equation
dot(delta) (1 / E_2 + phi_2 / (phi_1 E_1)) = -n dot(epsilon)^* delta (1 / sigma_2^* + phi_2 / (phi_1 sigma_1^*)) = -n dot(epsilon)^* delta P / (phi_1 sigma_1^* sigma_2^*)
:::

The last step puts the bracket over a common denominator and uses equilibrium, $phi_1 sigma_1^* + phi_2 sigma_2^* = P$.

**Step 5.** This has the form $dot(delta) = -delta \/ tau$, whose solution is the exponential decay $delta(t) = delta(0) e^(-t\/tau)$. Reading off $tau$ and multiplying through by $phi_1$,

::: equation
dot(epsilon)^* tau = (phi_1 / E_2 + phi_2 / E_1) (sigma_1^* sigma_2^*) / (n P)
:::

which is Part II, Proposition 5. The left side is the steady creep strain accumulated in one time constant. With equal moduli and similar stresses the right side is about $P \/ (n E)$: an elastic strain divided by $n$. As an illustration, at 100 MPa with $E = 146$ GPa and $n = 10$ it is 0.007 %.

That is the general rule worth remembering: **redistribution is complete once the creep strain is comparable with the elastic strain**, and faster for larger $n$. At plant stresses, where creep rates are very low, that can still be a very long time; your thesis estimated $10^4$ to $10^5$ h for uniaxial cases and concluded that the steady state will often not be reached in plant life. That conclusion is the reason Part II is about the time *before* the steady state.

### The pressurised thick cylinder

A long cylinder with bore radius $r_i$ and outer radius $r_e$ carries internal pressure $p$. By symmetry everything depends on the radius $r$ alone, and the cylinder is long enough that the axial strain is uniform (plane strain; taken as zero). Three statements hold whatever the material:

::: equation
underbrace((dif sigma_r) / (dif r) = (sigma_theta - sigma_r) / r, "equilibrium"), quad underbrace(epsilon_r = (dif u) / (dif r)\, quad epsilon_theta = u / r, "strain from displacement"), quad underbrace(sigma_r (r_i) = -p\, quad sigma_r (r_e) = 0, "boundary conditions")
:::

*Equilibrium* is the radial force balance on a thin slice of a ring: the radial stress on its outer face, acting on the longer arc, less that on its inner face, is balanced by the inward pull of the hoop stress on its two sides, which gives $dif (r sigma_r) \/ dif r = sigma_theta$. *Hoop strain* is $u \/ r$ because a ring of circumference $2 pi r$ stretches to $2 pi (r + u)$.

**Elastic solution (Lamé).**

**Step 1.** Eliminate $u$ between the two strains: since $u = r epsilon_theta$, $epsilon_r = dif (r epsilon_theta) \/ dif r$. This is compatibility.

**Step 2.** Hooke's law in plane strain: $E' epsilon_theta = sigma_theta - nu' sigma_r$ and $E' epsilon_r = sigma_r - nu' sigma_theta$, where $E' = E \/ (1 - nu^2)$ and $nu' = nu \/ (1 - nu)$.

**Step 3.** Put Step 2 into Step 1, and use equilibrium to replace $sigma_theta - sigma_r$ by $r dif sigma_r \/ dif r$. Everything cancels except $dif (sigma_r + sigma_theta) \/ dif r = 0$. So the sum $sigma_r + sigma_theta$ is a constant, written $2 K_1$.

**Step 4.** Equilibrium becomes $r dif sigma_r \/ dif r = 2 K_1 - 2 sigma_r$, which is $dif (r^2 sigma_r) \/ dif r = 2 K_1 r$. Integrating, $sigma_r = K_1 - K_2 \/ r^2$ and so $sigma_theta = K_1 + K_2 \/ r^2$.

**Step 5.** The boundary conditions give $K_1 = p \/ ((r_e \/ r_i)^2 - 1)$ and $K_2 = K_1 r_e^2$:

::: equation
sigma_r = -p ((r_e \/ r)^2 - 1) / ((r_e \/ r_i)^2 - 1), quad sigma_theta = p ((r_e \/ r)^2 + 1) / ((r_e \/ r_i)^2 - 1)
:::

**Steady-state creep solution (Norton).** In the steady state the stresses are constant, so all strain rates are creep rates, and the displacement rate $dot(u)$ takes the place of $u$.

**Step 1 (kinematics).** Creep does not change volume and there is no axial strain rate, so $dot(epsilon)_r + dot(epsilon)_theta = 0$, that is $dif dot(u) \/ dif r + dot(u) \/ r = 0$. The solution is $dot(u) = G \/ r$ with $G$ a constant. Hence $dot(epsilon)_theta = G \/ r^2$ and $dot(epsilon)_r = -G \/ r^2$. This step used no material property: the strain-rate field of a creeping cylinder is fixed by geometry up to one constant.

**Step 2 (axial stress).** The flow rule with zero axial creep rate requires the axial deviatoric stress to vanish, which gives $sigma_z = (sigma_r + sigma_theta) \/ 2$. Then $sigma_h = sigma_z$, the hoop deviatoric stress is $s_theta = (sigma_theta - sigma_r) \/ 2$, and the von Mises stress is $overline(sigma) = (sqrt(3) \/ 2)(sigma_theta - sigma_r)$.

**Step 3 (equivalent rate).** The flow rule for the hoop direction is $dot(epsilon)_theta = (3\/2)(dot(overline(epsilon)) \/ overline(sigma)) s_theta = (sqrt(3) \/ 2) dot(overline(epsilon))$. With Step 1, $dot(overline(epsilon)) = (2 \/ sqrt(3)) G \/ r^2$.

**Step 4 (material law).** Norton's law $dot(overline(epsilon)) = A overline(sigma)^n$ then gives $overline(sigma)$ proportional to $r^(-2\/n)$. Write this as $sigma_theta - sigma_r = K r^(-2\/n)$, with $K$ a constant made of $G$ and $A$.

**Step 5 (equilibrium).** $dif sigma_r \/ dif r = K r^(-2\/n - 1)$. Integrating, $sigma_r = H - (n \/ 2) K r^(-2\/n)$ with $H$ a constant.

**Step 6 (boundary conditions).** Zero at $r_e$ gives $H = (n\/2) K r_e^(-2\/n)$; $-p$ at $r_i$ then fixes $K$. The result is

::: equation
sigma_r = -p ((r_e \/ r)^(2\/n) - 1) / ((r_e \/ r_i)^(2\/n) - 1), quad sigma_theta = p ((2\/n - 1)(r_e \/ r)^(2\/n) + 1) / ((r_e \/ r_i)^(2\/n) - 1), quad sigma_z = (sigma_theta + sigma_r) / 2
:::

(the form in Webster and Ainsworth's book, which your thesis followed). Setting $n = 1$ recovers Lamé's stresses, as it must, because a linear creep law is mathematically the same as incompressible elasticity.

**Reading the result.** The von Mises stress is proportional to $(r_e \/ r)^(2\/n)$: still highest at the bore, but far flatter than the elastic $(r_e \/ r)^2$. For $n > 2$ the peak *hoop* stress moves from the bore to the outer surface. The axial stress being the mean of the other two is also what closed ends supply.

The material entered only at Step 4. If the creep strength varies with radius, Steps 1 to 3 are unchanged, Step 4 gives $overline(sigma)$ proportional to $kappa(r) r^(-2\/n)$, and Step 5 becomes an integral over the wall. That is the generalisation Part IV makes.

### Reference stress and bounding theorems

Two families of classical results deal with structures too complicated to solve.

The **reference stress** method replaces the structure by a uniaxial test at a single stress, $sigma_"ref" = P sigma_y \/ P_L$, where $P_L$ is the limit load for yield stress $sigma_y$. The creep displacement rate of the structure is then approximately that test's strain rate times a length scale, nearly independently of $n$. It is the basis of R5's rupture assessment (Ainsworth 2006 reviews it). The papers use "reference stress" in this sense only in passing; where Part III's Lean files use the phrase for the common factor $r$ in $sigma_i^* = r kappa_i$, that is a different, local usage.

For the cylinder the limit pressure follows from the equilibrium equation with the von Mises stress equal to yield everywhere, $sigma_theta - sigma_r = 2 sigma_y \/ sqrt(3)$: integrating $dif sigma_r \/ dif r = 2 sigma_y \/ (sqrt(3) r)$ across the wall gives $p_L = (2 \/ sqrt(3)) sigma_y ln(r_e \/ r_i)$, and so $sigma_"ref" = (sqrt(3) \/ 2) p \/ ln(r_e \/ r_i)$. The steady-state creep solution shows why the method works. From Section 3.3 the von Mises stress is $(sqrt(3) \/ n) p (r_e \/ r)^(2\/n) \/ ((r_e \/ r_i)^(2\/n) - 1)$. For large $n$, $x^(2\/n) - 1 approx (2\/n) ln x$, so this tends to $(sqrt(3) \/ 2) p \/ ln(r_e \/ r_i)$ at every radius: as $n$ grows the steady creep stress field flattens onto the reference stress.

The **bounding theorems** (Calladine and Drucker 1962; Martin; Leckie and Martin; Ainsworth 1977) bound global quantities such as displacement rates and energy dissipation without solving for the stress field. Chapter 3 of your thesis proved, within that framework and following a suggestion of Ainsworth, that reducing the creep coefficient anywhere in a structure by a factor between 0 and 1 cannot increase the global displacement rate. All such theorems share three limits, which your thesis stated: they concern the steady state, global quantities, and equivalent stress. Local stress, the transient and triaxiality are outside them. Those three gaps are, in order, the subjects of Parts II, III and IV.

## Relaxation and elastic follow-up

### Relaxation at fixed strain

Hold the total strain of a material point fixed. Then $sigma \/ E + epsilon_c$ is constant, so every increment of creep strain is paid for by an equal fall in elastic strain:

::: equation
dot(sigma) = -E dot(epsilon)_c = -E f(sigma)
:::

This is the stress relaxation test, and the idealisation of a dwell at a point whose surroundings are rigid.

### Elastic follow-up

Real surroundings are not rigid. Picture the creeping region, of length $l$ and modulus $E$, in series with the rest of the structure, which behaves as an elastic spring. "In series" means the same stress $sigma$ passes through both. The spring extends by $sigma \/ k$, so $k$ is its stiffness as stress per unit extension. The two ends of the assembly are held fixed.

**Step 1 (compatibility).** The extension of the region plus the extension of the spring is constant:

::: equation
l (sigma / E + epsilon_c) + sigma / k = "constant"
:::

**Step 2.** Differentiate in time: $l (dot(sigma) \/ E + dot(epsilon)_c) + dot(sigma) \/ k = 0$.

**Step 3.** Solve for the creep rate:

::: equation
dot(epsilon)_c = -(Z / E) dot(sigma), quad Z = 1 + E / (k l)
:::

$Z$ is the **elastic follow-up factor**. The term $E \/ (k l)$ is the compliance of the surroundings, $1 \/ k$, divided by the compliance of the creeping region, $l \/ E$. Rigid surroundings ($k -> infinity$) give $Z = 1$, which is the relaxation test. Very soft surroundings ($k -> 0$) give $Z -> infinity$: the spring holds the stress up however much the region creeps, which is a dead load. Physically, as the region relaxes the spring unloads, and its stored elastic strain "follows up" into the region, feeding it more creep strain for the same stress drop.

Step 3 also gives the definition used when $Z$ is taken from an inelastic analysis of a real structure, where there is no identifiable spring: $Z$ is the creep strain gained divided by the elastic strain released, $Delta epsilon_c \/ (Delta sigma \/ E)$.

**Step 4 (material law).** With $dot(epsilon)_c = f(sigma)$, Step 3 becomes the relaxation equation

::: equation
dot(sigma) = -(E / Z) f(sigma)
:::

which is the equation every code uses (ASME writes $q$ for $Z$).

Three consequences are used constantly.

**Creep strain per dwell.** Integrate Step 3 over the dwell, from stress $sigma_0$ to $sigma_T$:

::: equation
Delta epsilon_c = Z (sigma_0 - sigma_T) / E
:::

$Z$ times the elastic strain of the stress drop, whatever the creep law. However long the dwell, the creep strain cannot exceed $Z sigma_0 \/ E$.

**The path in stress-strain space.** The total local strain is $epsilon = sigma \/ E + epsilon_c$. Its rate, using Step 3, is $dot(epsilon) = dot(sigma) \/ E - (Z \/ E) dot(sigma) = -((Z - 1) \/ E) dot(sigma)$. So on stress-strain axes the dwell is a straight line of slope $dif sigma \/ dif epsilon = -E \/ (Z - 1)$: vertical for $Z = 1$ (pure relaxation), horizontal for $Z -> infinity$ (constant stress, forward creep). Everything else lies between.

**Norton closed form.** With $f = A sigma^n$ and constant $Z$ the relaxation equation is $dot(sigma) = -(E A \/ Z) sigma^n$. Separate the variables, $sigma^(-n) dif sigma = -(E A \/ Z) dif t$, and integrate from $sigma_0$ at $t = 0$: $(sigma^(1 - n) - sigma_0^(1 - n)) \/ (1 - n) = -E A t \/ Z$. Rearranged,

::: equation
sigma(t) = [sigma_0^(1 - n) + (n - 1) E A t \/ Z]^(1\/(1 - n))
:::

Time appears only as $A t \/ Z$: a dwell with follow-up $Z$ is the pure-relaxation dwell slowed down by the factor $Z$. Stress stays higher for longer, which is why follow-up raises creep damage.

### Where Z comes from, and what the codes say

The idea is usually traced to Robinson's 1955 paper on steam piping, where a short weak length of pipe absorbs the thermal expansion of a long stiff run. Boyle and Nakamura (1987) survey the theory. In a real structure $Z$ is not a geometric constant: it depends on what else is creeping and can vary through the dwell, which is why its definition and its value are both matters of judgement.

Ainsworth's 2006 review describes three routes in R5. Relaxation may be neglected, which "is equivalent to taking Z as ∞ and results in a conservative estimate of creep damage in any situation". For cycles that are nearly isothermal with small primary loads the factor "may be conservatively bounded by the value Z = 3". Or it may be found by inelastic analysis, with the remark that "it is conservative to overestimate Z". RCC-MR likewise uses 3 unless a lower value is justified. Part I takes these three statements and asks under exactly which conditions each is true.

Measurements with a controlled follow-up exist for 316H: Wang, Coules, Truman and Smith (2018) ran rigs at 550 °C with factors between 1 and 23, and ORNL ran creep-fatigue tests at 815 °C with factors of 1, 6 and 12 (Wang, Jetter, Messner and Sham 2019). Part I compares its model with both.

### Follow-up with a primary load

If part of the stress is sustained by a primary load, it cannot relax away. R5 practice, in the published accounts that Part I cites, lets only the creep rate in excess of the rate at the sustained stress $sigma_"ss"$ drive relaxation:

::: equation
dot(sigma) = -(E / Z_s) (f(sigma) - f(sigma_"ss"))
:::

The stress then relaxes towards $sigma_"ss"$ and not towards zero, and the creep strain is forward creep at $sigma_"ss"$ plus a follow-up part. $Z_s$ is the factor defined after the steady creep strain has been subtracted, which Ainsworth and Kim (2020) describe as an alternative definition given in R5. It is not numerically the same as $Z$, a point Part I makes exact.

### Two bars as a follow-up problem

Bars in parallel are a follow-up problem in disguise. The derivation uses the same two rate equations as the time constant in Section 3, but without assuming Norton's law or small departures.

**Step 1.** Compatibility in rate form: $dot(sigma)_1 \/ E_1 + f_1 (sigma_1) = dot(sigma)_2 \/ E_2 + f_2 (sigma_2)$.

**Step 2.** Equilibrium in rate form: $dot(sigma)_1 = -(phi_2 \/ phi_1) dot(sigma)_2$.

**Step 3.** Substitute Step 2 into Step 1 and collect the stress rate: $dot(sigma)_2 (1 \/ E_2 + phi_2 \/ (phi_1 E_1)) = f_1 (sigma_1) - f_2 (sigma_2)$.

**Step 4.** Multiply by $E_2$:

::: equation
dot(sigma)_2 = -(E_2 / Z) (f_2 (sigma_2) - f_1 (sigma_1)), quad Z = 1 + (phi_2 E_2) / (phi_1 E_1)
:::

This is Part II, Proposition 2. It is the primary-load equation above with bar 1 playing the spring. The factor is the classical elastic one: the compliance of bar 1 as bar 2 sees it, $phi_2 \/ (phi_1 E_1)$, over the compliance of bar 2, $1 \/ E_2$. The partner's creep appears as the subtracted rate, just as the creep at the sustained stress does in the primary-load equation.

For a layer of 7.7 % of the section with equal moduli, the layer has $Z = 1 + 0.077 \/ 0.923 = 1.08$ and the bulk has $Z = 1 + 0.923 \/ 0.077 = 13$. So a thin hard layer relaxes almost as in a fixed-strain test, relative to the bulk's creep, while the bulk hardly notices the layer. This identification is known, and it is what lets Part II carry the single-point results of Part I over to a layered section.

## Creep damage

### Rupture, and two ways of counting

A creep test ends in rupture at time $t_r$ and strain $epsilon_f$. The **Monkman-Grant** relation observes that $dot(epsilon)_"min" t_r$ is roughly constant for a material, which already says that failure is better described by a strain than by a time.

Under varying stress there are two ways to add up damage.

**Time fraction** (Robinson's life-fraction rule) sums time spent over time to rupture at the current stress:

::: equation
d_c = integral_0^T (dif t) / (t_r (sigma(t)))
:::

It is the basis of ASME Section III Division 5.

**Ductility exhaustion** sums creep strain over the strain available:

::: equation
d_c = integral_0^T (dot(epsilon)_c) / (epsilon_f) dif t
:::

It is the basis of R5 (Eq. 2.9 of your thesis). Failure is $d_c = 1$ in both.

The two rules are one rule if $epsilon_f = dot(epsilon)_c t_r$ at every stress, that is if the Monkman-Grant product is used as the ductility: then $dot(epsilon)_c \/ epsilon_f = 1 \/ t_r$ and the two integrands are identical. They part company when the ductility is something else, for instance a lower-shelf value that applies at rates far below those of rupture tests.

In a relaxation dwell the two behave very differently. Time fraction is dominated by the first moments at high stress, because $t_r$ falls steeply with stress. Ductility exhaustion follows the creep strain, which is bounded by $Z (sigma_0 - sigma_T) \/ E$ however long the dwell lasts, so its sensitivity is to the ductility assumed at low rates late in the dwell.

### Why ductility depends on strain rate

Creep fracture in austenitic steels is by nucleation, growth and linking of grain-boundary cavities. The growth mechanism changes with strain rate, and Hales set out three regimes (reviewed in Section 2.1.2 of your thesis):

| Regime | Strain rate | Cavity growth controlled by | Ductility |
|---|---|---|---|
| I | high | plastic or viscoplastic flow of the matrix around the cavity | constant: the **upper shelf** |
| II | intermediate | diffusion of vacancies along the boundary | falls as rate falls: the **transition** |
| III | low | diffusion constrained by the slow deformation of the surrounding grains | constant: the **lower shelf** |

Holdsworth proposed a fourth regime at very low rates where over-ageing restores some ductility. For 316H at 550 °C your thesis fitted shelves of 13.6 % and 0.9 % to Mehmanparast's data, and noted that the lower shelf is poorly known because the tests that would fix it take too long. That uncertainty is a recurring theme: plant operates near or on the lower shelf, and tests do not.

### Stress-modified ductility exhaustion

A ductility that depends on rate alone does not collapse test data at different stresses and temperatures. Spindler's stress-modified form (SMDE) adds stress and temperature (Eq. 2.5 of your thesis):

::: equation
epsilon_f = min(epsilon_U, max(epsilon_L, beta_0 exp(beta_1 \/ T_"K") dot(epsilon)^(beta_2) sigma^(beta_3)))
:::

The papers write the transition branch at one temperature as $epsilon_f = C dot(epsilon)^(n_1) sigma^(-m_1)$, so $n_1 = beta_2$ and $m_1 = -beta_3$. For one cast of 316H, Spindler (2006) gives $n_1 = 0.84$ and $m_1 = 4.3$. The constants used in assessments are in R66 and are not public.

The damage rate on the transition branch is then

::: equation
dot(D) = (dot(epsilon)) / (epsilon_f) = (dot(epsilon)^(1 - n_1) sigma^(m_1)) / C
:::

With $n_1$ close to one, damage rate is only weakly dependent on strain rate and steeply dependent on stress. For Norton creep put $dot(epsilon) = A sigma^n$ into the numerator: $dot(D) = A^(1 - n_1) sigma^(n(1 - n_1) + m_1) \/ C$. With $n = 10$, $n_1 = 0.84$ and $m_1 = 4.33$ the stress exponent is $10 times 0.16 + 4.33$, about 6. Both facts drive results in the papers: the first is behind Part I's finding that the fastest creep law is not always the most damaging, and the second is behind Part III's factor of 2.5 to 5.0 at the surface of a graded layer.

**Damage of a relaxation dwell.** The damage integral can be taken over stress instead of time. From Section 4.2, $dot(epsilon)_c dif t = -(Z \/ E) dif sigma$, so

::: equation
d_c = integral_0^T (dot(epsilon)_c) / (epsilon_f) dif t = Z / E integral_(sigma_T)^(sigma_0) (dif sigma) / (epsilon_f)
:::

with the ductility evaluated at the stress, and the creep rate, of each point on the relaxation curve. This is where Part I starts. Two cases show its use.

*Lower shelf.* The ductility is the constant $epsilon_L$ and the integral is immediate:

::: equation
d_c = (Z (sigma_0 - sigma_T)) / (E epsilon_L)
:::

No creep law is needed beyond the stress drop. This is an R5 relation, and Part I generalises it.

*Transition branch with Norton creep.* Here $epsilon_f = C (A sigma^n)^(n_1) sigma^(-m_1)$, so the integrand is a power of stress and

::: equation
d_c = Z / (E C A^(n_1)) integral_(sigma_T)^(sigma_0) sigma^(m_1 - n n_1) dif sigma
:::

The creep coefficient $A$ now acts twice, in opposite directions. A faster-creeping material has a larger factor $A^(n_1)$ underneath, because faster creep means higher ductility, which lowers the damage. It also relaxes further in the same time, which lowers $sigma_T$ and widens the range of integration, which raises the damage. Which wins depends on how far the dwell has relaxed. That competition is the origin of Part I's result that the fastest creep law is not always the most damaging.

### How the methods compare with tests

The most direct recent comparison is Petkov, Messner and Spindler (2026) on Alloy 617, using uniaxial creep-fatigue tests and pressurised feature tests that include follow-up. As summarised in the literature survey made for this project, with best-estimate properties the mean ratio of predicted to observed life in the feature tests was about 0.13 for time fraction, 1.25 for ductility exhaustion and 1.07 for SMDE, with SMDE also the least scattered. Spindler's own papers (2006, 2007) make the case for SMDE on 316H. Spindler and Payten (2011) is the fullest account of the advanced methods; it was not read for this work because of the publisher's terms on automated use, and is worth reading in person.

## Multiaxial ductility

### Triaxiality

Cavities grow faster under hydrostatic tension, so ductility falls as the **triaxiality** $sigma_h \/ overline(sigma)$ rises. Uniaxial tension has triaxiality 1/3. The effect is expressed as a **multiaxial ductility factor**, the ratio of multiaxial to uniaxial ductility, which is one at 1/3 by construction. Your thesis (Section 2.1.3) compared the main models:

Values for standard stress states, from the definitions in Section 2.2:

| Stress state | $sigma_h \/ overline(sigma)$ |
|---|---|
| Uniaxial compression | −1/3 |
| Pure shear | 0 |
| Uniaxial tension | 1/3 |
| Thin closed tube under pressure, steady creep | $1 \/ sqrt(3)$ = 0.58 |
| Equal biaxial tension | 2/3 |

*Rice and Tracey* (growth of a spherical void in a rigid-plastic matrix):

::: equation
"MDF" = exp(1 / 2 - (3 sigma_h) / (2 overline(sigma)))
:::

*Cocks and Ashby* (cavity growth by power-law creep of the surrounding material):

::: equation
"MDF" = sinh(2 / 3 dot (n - 1\/2) / (n + 1\/2)) / sinh((2 sigma_h) / (overline(sigma)) dot (n - 1\/2) / (n + 1\/2))
:::

*Spindler* (2004; semi-empirical, fitted to multiaxial creep data on 304 and 316 steels, and the one R5 uses):

::: equation
"MDF" = exp[p (1 - sigma_1 / overline(sigma)) + q (1 / 2 - (3 sigma_h) / (2 overline(sigma)))]
:::

with $sigma_1$ the maximum principal stress, and $p = 0.15$, $q = 1.25$ for 316 steel. The $q$ term has the form of Rice and Tracey's void growth, and the $p$ term adds an empirical dependence on the maximum principal stress. Spindler published more than one set of constants, including a set for a ductility that depends on rate; Parts III and IV evaluate all three published sets.

**Where these forms come from.** Rice and Tracey solved for the growth of an isolated spherical void in a plastically deforming matrix and found, at high triaxiality, that the void radius $R$ grows as $dif R \/ R = 0.283 exp(3 sigma_h \/ (2 overline(sigma))) dif overline(epsilon)$. If failure occurs when the void reaches a fixed size relative to its start, the strain to failure is proportional to $exp(-3 sigma_h \/ (2 overline(sigma)))$. Dividing by the uniaxial value, where the exponent is $-1\/2$, gives the factor above. Cocks and Ashby's form arises the same way from a growth rate proportional to their sinh term. In each case the multiaxial ductility factor is a ratio of void growth rates, uniaxial over multiaxial, and that is why it is one in uniaxial tension by construction.

### Two worked values

*Uniaxial tension.* $sigma_1 = overline(sigma)$ and $sigma_h = overline(sigma) \/ 3$, so the exponent is $p dot 0 + q(1\/2 - 1\/2) = 0$ and the factor is one.

*Thin pressurised tube with closed ends, in steady creep.* $sigma_r approx 0$, $sigma_z = sigma_theta \/ 2$. Then $overline(sigma) = (sqrt(3) \/ 2) sigma_theta$, $sigma_h = sigma_theta \/ 2$, the triaxiality is $1 \/ sqrt(3) = 0.58$, and $sigma_1 \/ overline(sigma) = 2 \/ sqrt(3) = 1.15$. With $p = 0.15$ and $q = 1.25$ the exponent is $0.15(1 - 1.155) + 1.25(0.5 - 0.866) = -0.48$ and the factor is 0.62. So a tube surface has about six tenths of the uniaxial ductility before any layer is considered. This number is the starting point of Part IV, which shows that an outer layer does not change it.

### Low and negative triaxiality

Below 1/3 the picture is less settled. Shear-dominated states can reduce ductility by a different mechanism (Tvergaard; Wierzbicki and Bao, reviewed in your thesis), and under sufficiently compressive states no cavity growth is expected; R5 treats compressive dwells by rule. This matters for a carburised layer because a hard layer on a softer core can sit in hoop compression, which lowers its triaxiality. Part III works out how much for a round test bar.

## Carburisation of Type 316H in reactor gas

### Mechanism

This follows Section 2.2 of your thesis. In AGR coolant (carbon dioxide with carbon monoxide, methane, hydrogen and water) the steel forms a **duplex oxide**: an outer magnetite and an inner spinel. Carbon is deposited at the metal-oxide interface, principally by the Boudouard reaction $2 "CO" -> "C" + "CO"_2$, and diffuses inward. A chromium-rich healing layer can stop the process, but between about 480 and 600 °C it may never form, so oxidation and carburisation continue through life. In the metal the carbon precipitates as chromium-rich carbides ($"M"_(23) "C"_6$, $"M"_7 "C"_3$), heavily in the first grains and along grain boundaries below them. Carbon ingress is diffusion-controlled, so profiles are roughly error-function shaped.

### What is measured

| Property | Bulk | Layer | Source, as reviewed in your thesis |
|---|---|---|---|
| Hardness | about 180 HV | 300 HV typical, 450 to 600 HV at the surface | Chevalier; Palkó; Younes; ex-service components |
| Depth | | up to about 500 µm in plant; defined as hardness 10 % above bulk | Chevalier |
| 0.2 % proof stress | | about 400 MPa (Ramberg-Osgood fit to global response); 516 MPa (Wisbey) | Chevalier; Wisbey |
| Young's modulus | | about 25 % higher at room temperature, by nanoindentation | Younes |
| Creep rate | $A_0$ | $A_0 \/ 22$, from one hollow specimen with 57 % of its area carburised that crept 6.4 times more slowly | Chevalier |
| Creep ductility | 2.6 % lower bound | 1 %, with 0.75 % for assessment: a factor of 3.5 | Chevalier, from interrupted tests |

Every layer property in that table was inferred from the *global* response of a carburised specimen through a model that treats the layer as one uniform material. None was measured on layer material directly. The creep factor of 22 and the ductility of 0.75 % each rest on very few tests. Kimmins' correlation $sigma_(0.2) = 1.73 "HV" - 106$ MPa links proof stress to hardness for aged, not carburised, material and was used only as an indication.

### How assessment treats it

The oxide is treated as metal loss. The layer is too thick for that to be reasonable, so, as your thesis recorded, there were two options: treat the section as homogeneous with a creep ductility reduced by 3.5, or treat it as bi-metallic with layer properties. EDF's published summary (Chevalier 2018), as reported in the survey made for this project, described the simplified approach as taking the penalty of reduced ductility without the benefit of the layer's higher strength: very conservative at low strain ranges, and potentially non-conservative for short dwells at high strain ranges when the stress mismatch between layer and bulk is severe.

Your thesis examined exactly that trade. Its steady-state analysis found that the benefit depends on the carburised area fraction, that a two-bar model understates the surface stress of a graded layer with the same global creep rate, and that a bi-layer cylinder leaves the layer's triaxiality unchanged. It stated what it left out: the transient, local quantities, and carburising under load.

### Since 2019

From the survey of the open literature made at the start of this project:

- **Sectioned creep tests on pre-carburised ex-service 316H** (Eaton-Mckay, Yan, Callaghan and Jimenez-Melero 2022): interrupted tests at 550 °C and 200 to 270 MPa on 7 mm specimens with layers of 34 to 144 µm. The layer lowers the minimum creep rate with an almost unchanged stress exponent; intergranular cracks are present in the layer by 0.5 % creep strain and reach about the layer depth by 1 %; above about 318 MPa the layer cracks on loading. These are the data Parts II and III read.
- **Carburisation is coupled to stress** (Rafferty and co-workers 2023 to 2026): hardening and carbon penetration are greater under sustained load, so carburising under load is the plant condition and not an idealisation.
- **Crack growth** is accelerated in pressurised simulated reactor gas compared with inert or steam controls (Rafferty and Scenini; Zimina and co-workers).
- Not found in the open literature: creep-fatigue endurance data for carburised material, a direct creep test on layer material, or any rigorous analysis of the layered problem before the steady state.

## Where each paper sits

| Topic above | Paper | What is taken as known | What the paper adds |
|---|---|---|---|
| Relaxation with follow-up; ductility exhaustion with a rate- and stress-dependent ductility (Sections 4 and 5) | Part I | The relaxation equation, its primary-load form, the guidance on $Z$, the lower-shelf estimate | For Norton creep the dwell damage is a reference damage times one master curve of the relaxation ratio; its peak bounds the damage without any creep coefficient; with a rate-dependent ductility the fastest creep law is not always the worst case, with a test for when it is; exact conditions for "larger $Z$ is conservative" |
| Two bars in parallel; follow-up between the bars (Sections 3.2, 4.5) | Part II | The steady state; the one-equation reduction with the elastic $Z$ | Bounds that hold before the steady state for any start of the dwell and any number of slices (the allowance); which uniform layer replaces a graded one; published creep rates need a layer 1.8 to 2.3 times as strong as the bulk, not 1.35 |
| Ductility through the layer; damage in a graded layer; carburising under load (Sections 5.3, 7) | Part III | That slices straining together share a creep strain to within an elastic strain; that sideways stresses in a uniaxial specimen matter little | Crack depth follows creep strain and hardly rate; an effective ductility rising from about zero at the surface to about 1.4 % at the carburised depth; the uniform layer understates surface damage rate by 2.5 to 5.0; a bound on the difference between pre-carburised tests and plant |
| The pressurised cylinder; multiaxial ductility (Sections 3.3, 6) | Part IV | The steady-state cylinder solution | The steady state for any radial grading; an outer layer does not change the multiaxial ductility factor at the surface (0.62) and never raises triaxiality within itself; a prediction of 0.70 to 0.77 % hoop strain for cracking to reach the carburised depth in a tube, which no test was available to check |

In each paper the "known" column is stated in a short setting section and the "adds" column is the body. Novelty is claimed only in the sense that the results were not found in the literature searched, which excluded R5, R6, R66 and internal reports.

## Reading list

Grouped by topic; these are the sources the papers and your thesis cite, and the best places to go back to.

**Procedure and overview**

- R. A. Ainsworth, "R5 procedures for assessing structural integrity of components under creep and creep-fatigue conditions", *International Materials Reviews* 51 (2006) 107 to 126. The public account of R5 Volume 2/3, and the source of the three statements on $Z$.
- G. A. Webster and R. A. Ainsworth, *High Temperature Component Life Assessment* (1994). Steady-state solutions, reference stress, the cylinder.
- R. A. W. Bradford, tutorial notes on R5 Volume 2/3 (sessions on materials data, relaxation and follow-up, creep mechanisms), public on the author's website.

**Elastic follow-up**

- E. L. Robinson, "Steam-piping design to minimize creep concentrations", *Transactions of the ASME* 77 (1955) 1147 to 1158.
- J. T. Boyle and K. Nakamura, "The assessment of elastic follow-up in high temperature piping systems: overall survey and theoretical aspects", *International Journal of Pressure Vessels and Piping* 29 (1987) 167 to 194.
- R. A. Ainsworth and Y. J. Kim, "Fracture assessments with elastic follow-up for combined primary and secondary loadings, part 1", *Engineering Fracture Mechanics* 225 (2020) 106788.
- Y. Q. Wang, H. E. Coules, C. E. Truman and D. J. Smith, "Effect of elastic follow-up and ageing on the creep of an austenitic stainless steel", *International Journal of Solids and Structures* 135 (2018) 219 to 232.

**Creep damage and ductility**

- M. W. Spindler, "The multiaxial creep ductility of austenitic stainless steels", *Fatigue and Fracture of Engineering Materials and Structures* 27 (2004) 273 to 281.
- M. W. Spindler, "An improved method to calculate the creep-fatigue endurance of Type 316H stainless steel", Liège conference 2006, 1673 to 1682.
- M. W. Spindler, "An improved method for calculation of creep damage during creep-fatigue cycling", *Materials Science and Technology* 23 (2007) 1461 to 1470.
- M. W. Spindler and W. M. Payten, "Advanced ductility exhaustion methods for the calculation of creep damage during creep-fatigue cycling", *Journal of ASTM International* 8 (2011). To be read in person.
- M. Petkov, M. Messner and M. Spindler, time fraction against ductility exhaustion on Alloy 617 feature tests, *Fatigue and Fracture of Engineering Materials and Structures* 49 (2026) 2429 to 2448.

**Two-material structures and bounding**

- T. H. Hyde, K. Yehia and W. Sun, "Observations on the creep of two-material structures", *Journal of Strain Analysis* 31 (1996) 441 to 461.
- C. R. Calladine and D. C. Drucker (1962), and the later bounding theorems of Martin, Leckie, Ponter and Ainsworth, as reviewed in Chapter 3 of your thesis.

**Carburisation**

- J. Cakstins, PhD thesis, University of Manchester (2020), Chapter 2 for the review and Chapters 3, 6 and 7 for the analysis.
- C. Eaton-Mckay, K. Yan, M. D. Callaghan and E. Jimenez-Melero, "Creep performance of carburized 316H stainless steel at 550 °C", *Journal of Nuclear Materials* 558 (2022) 153329.
- M. Chevalier's ASME conference papers on carburisation and R5 (2015, 2018), and the R5/R6 Newsletter number 56 for the current position.
