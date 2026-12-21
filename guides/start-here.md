title: Start here
subtitle: A map of the series Machine-checked creep mechanics and of the guides to it
date: Guide, 19 December 2026
byline: A companion to the papers by **Janis Cakstins**
status: A map of four papers and six guides. It adds no results. Written by Claude, an AI model made by Anthropic, at the author's request. Where a guide and a paper differ, the paper is right.
---

## What is in this set

There are four papers and six guides.

| Document | What it is | Pages |
|---|---|---|
| *Background for the four papers* | The established mechanics and literature the papers build on, in textbook order, with a nomenclature and each equation derived from first principles: redistribution, the pressurised cylinder, elastic follow-up, ductility exhaustion, multiaxial ductility, carburisation | 16 |
| *A reader's guide to Part III* | Creep damage through a carburised layer | 13 |
| *A reader's guide to Part II* | Stress redistribution in two-material creep | 16 |
| *A reader's guide to Part IV* | Creep damage in a carburised cylinder | 15 |
| *A reader's guide to Part I* | Elastic follow-up and creep damage in a dwell | 16 |
| *Start here* | This map | 4 |

Each reader's guide has the same shape: what the paper claims and on what kind of evidence; the model in equations; the mathematical tools the proofs use, each explained once; then one section per main result with the statement, the proof step by step with the compressed algebra filled in, a check with numbers, what each hypothesis does, and where the result stops. Each ends with a table of evidence and a notation list.

The guides assume you know creep. What they explain is the part an engineering training does not cover: how a proof is put together, why an inequality holds for *every* admissible creep law and not only for the one that was computed, and what a machine-checked statement does and does not establish.

**A suggested order.** Read *Background* first if elastic follow-up, the stress-modified ductility or Spindler's factor have faded. Then Part III, which holds the main findings on carburisation and proves the one bound from Part II that it needs. Then Part II for the mechanics underneath, Part IV for tubes, and Part I last: it is about a single material point in a relaxation dwell and stands on its own.

## What the four papers found

Each line gives the finding and, in brackets, the kind of evidence. Section 3 says what those kinds are worth.

### Part I: elastic follow-up and creep damage in a dwell

- For Norton creep and a ductility of the stress-modified form between its shelves, the damage of a relaxation dwell is a reference damage, which contains no creep coefficient, times one **master curve** of the relaxation ratio $x = sigma_T \/ sigma_0$. [proved; Lean]
- That curve has a single peak at a ratio $x^*$ fixed by the creep and ductility exponents alone; it is 0.45 for the base ductility curve. The peak bounds the damage of a dwell **whatever the creep coefficient**. [proved; Lean]
- So the fastest creep law of a scatter band is not always the most damaging one. It is when the ductility does not depend on rate; when it does, there is a simple test in terms of $x^*$. [proved; sizes from a numerical study with public data]
- The familiar rules (a larger $Z$ is conservative; neglecting relaxation is conservative) hold exactly when the damage rate does not fall with stress, and the paper gives the conditions and a counterexample for a general hardening law. [proved; Lean]
- With nothing fitted, the relaxation equation with follow-up reproduces 17 of 18 published relaxation tests to within 16 MPa. [published data]

### Part II: stress redistribution in two-material creep

- Before the steady state, for any start of the dwell and any number of slices, every creep strain, the total strain and every stress stay within the spread of the elastic over-strains at loading: the **redistribution allowance**. [proved; Lean]
- For the bar that sheds load, the single-point relaxation equation with primary load is an upper bound on stress and damage. [proved; Lean]
- A uniform layer with the area-mean creep strength reproduces the creep rate of a graded layer exactly, but not the stress inside it; the surface stress is 1.23 to 1.45 times the uniform layer's if creep strength follows hardness. [proved; size depends on that assumption]
- Published creep rates of specimens with a 138 µm layer need a layer 1.8 to 2.3 times as strong in creep as the bulk. That agrees with its hardness and proof stress, and not with the earlier creep-rate ratio of 22, which is a strength ratio of 1.35. [published data read through the model]

### Part III: creep damage through a carburised layer

- The creep strain the specimen records is the creep strain of every slice of the layer, to within the allowance. [proved; Lean]
- In 23 sectioned tests, crack depth follows creep strain and hardly creep rate. [published data]
- Read together, these give an effective ductility that rises from about zero at the surface to 1.36 to 1.44 % at the carburised depth. No single ductility describes the layer. [published data read through a proved statement]
- A uniform layer of the mean strength understates the damage rate at the surface by a factor of 2.5 to 5.0. [formula proved; size needs a published ductility law and strength following hardness]
- A layer that forms under load lags the section in creep strain by at most an elastic strain, so a pre-carburised specimen can have up to about 0.4 % more creep strain in its layer than plant would. [identity proved; one condition observed in a solver]
- Radial and hoop stress in a round test bar vanish in the steady state and change the surface damage by a few per cent before it, in the safe direction. This agrees with what was already known for uniaxial specimens. [proved for the steady state; sizes from a solver]

### Part IV: creep damage in a carburised cylinder

- At a pressure-free surface of a closed-ended tube the triaxiality is $1 \/ sqrt(3)$ with or without a layer, and Spindler's factor there is one number, 0.62 for the rate-free constants. A layer on the outside does not change the multiaxial ductility of the surface. [proved; Lean]
- A layer that hardens towards the surface lowers the triaxiality within itself and never raises it. [inequality proved in Lean; the equality case by computer algebra]
- The uniform layer with the mean strength again gives the creep rate exactly and understates the von Mises stress at the surface, by 1.23 to 1.46. [by hand from proved statements; size depends on strength following hardness]
- If Spindler's factor holds in the layer, cracking that reached the carburised depth at 1.36 to 1.44 % strain in the uniaxial tests would reach it in a tube at a hoop strain of 0.70 to 0.77 %. [a prediction; no test was available to check it]

## Kinds of evidence, and what each is worth

The papers label every claim with one of these, and the guides keep the labels.

| Label | What was done | What it establishes | What it does not |
|---|---|---|---|
| **Proved, checked in Lean** | The statement and its proof were written in the Lean proof assistant and accepted by its kernel | That the conclusion follows from the hypotheses exactly as written, with no step missed | That the hypotheses describe a real component. The model is a judgement |
| **Computer algebra** | An identity was verified symbolically (SymPy) | That two expressions are equal as formulas | Inequalities, limits and statements about all functions of a class |
| **Solver** | The equations were integrated numerically for stated cases | What happens in those cases, to the accuracy of the solver | Anything about cases not run. An observation in a solver is not a theorem |
| **Published data** | Numbers from the cited papers were analysed | What those tests show | More than those tests: mostly one laboratory, one or two casts |
| **Read through the model** | A proved statement was used to interpret published data | The interpretation, if the model holds for those specimens | That the model holds for them |
| **Not found in the literature** | A search of public sources | That the search did not find it | That it is new. R5, R6, R66 and internal reports were not available |

The distinction that matters most in practice is between the first and third rows. A proved bound holds for every creep law in the stated class and every time; a solver result holds for the laws and times that were run. Where a paper relies on the solver for a step of an argument (Corollary 7 of Part III is the clearest case), it says so, and the guide repeats it.

**What "checked in Lean" looks like.** Every numbered result carries a label such as D2 or C7. The file `docs/statements.md` in each repository lists the exact Lean text of each, with Lean's own report of which axioms it depends on (three standard ones) and whether any proof is incomplete (none is). Section 3.6 of the Part III guide reads one such statement line by line. The hypotheses in the Lean statement are the authoritative ones: if the prose and the Lean text differ, the Lean text is what was proved.

## The mathematical toolkit, in one place

The same handful of ideas recurs in all four papers. Each is explained where it is first needed; this is the index.

| Idea | In one sentence | Explained in |
|---|---|---|
| Non-decreasing creep law | The only property of the creep law most proofs use is that more stress never gives less rate, so the results hold for Norton, sinh and shelved laws alike | Part III guide, 3.2 |
| Right derivative $D^+$ | The forward-looking slope, which exists at kinks and is all an argument about "what happens next" needs | Part III guide, 3.1; Part I guide |
| Comparison principle | If $u$ starts at or below $v$, and the slope of $u$ is no greater than that of $v$ at every instant when $u$ is above $v$, then $u$ never gets above $v$; no solving needed | Part I guide (Lemma 1) |
| Barrier or fence | To show a solution never crosses a level, look at the first instant it would, and show its slope there points back | Part III guide, 3.4 |
| Equilibrium as a sign constraint | Deviations from the steady state, weighted by positive areas, sum to zero, so they cannot all have one sign | Part III guide, 3.3 |
| Time to stress | In a relaxation dwell stress falls steadily, so an integral over time can be rewritten as an integral over stress; this is where the lower-shelf estimate and the master curve come from | Part I guide |
| Means and convexity | A mean cannot exceed its largest member; the mean of a convex function is at least the function of the mean (Jensen) | Part II guide |
| Integrating from a known end | A first-order equation plus one boundary value fixes the solution; the free surface or the axis supplies the value | Part III guide, 3.5; Part IV guide |

If one idea is worth the effort, it is the barrier argument. Almost every inequality in the series, from "a larger follow-up factor gives a higher stress" to the allowance, is proved by supposing a first crossing and showing it cannot happen.

## Checking things yourself

Everything can be regenerated from the two public repositories, `jcakstins/creep-lean` (Part I) and `jcakstins/two-material-creep` (Parts II to IV). With the `mise` tool installed, `mise run reproduce` rebuilds the Lean proofs, confirms no statement is left unproved, reruns the computer algebra and the unit tests, and reruns each numerical study and compares it with the stored results. No number in a paper's text, tables or figures is typed by hand, except published test data and constants, which are entered once in the code with their sources.

## Limits that apply to everything

- R5, R6, R66 and RCC-MR are proprietary and were not consulted. Statements about them come from published accounts.
- The papers are drafts, not peer reviewed. The proofs, code, studies and text were generated by an AI model under the author's direction; the Lean check is independent of that model, and the modelling judgements are not checked by anything.
- The carburisation data are from published tests on pre-carburised specimens, mostly from one laboratory. Crack depths were read from an accepted manuscript and have not been checked against the journal version by a person.
- Wherever a size is quoted for a graded layer, it assumes that creep strength is proportional to hardness and that the hardness profile has one of three assumed shapes. The formulas do not depend on this; the numbers do.
- Loading is monotonic. Cyclic plasticity and the evolution from cycle to cycle are outside all four papers.
