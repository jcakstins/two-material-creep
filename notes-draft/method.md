# How the results were produced, and how far to trust them

*Draft for the opening note, under review. The diagram's source is `method.mmd`.*

## The method in one picture

![The method](method.png)

Orange boxes are human judgement. Blue boxes are computation, which can be wrong. Green boxes are the only part that is certain, and they are certain only about the model.

## What Lean is

Lean is a programming language for mathematics. A theorem is typed in with every assumption stated, and a proof is typed in as a sequence of steps. A small, fixed program at Lean's core then checks each step against the rules of logic and a handful of standard axioms. If any step does not follow, the proof is rejected. Nothing is taken on trust: not the author, not the argument's plausibility, not "it is easy to see that".

Mathematicians have used Lean for about a decade to check proofs too long for referees to check by hand. A shared library, Mathlib, holds the standard results of analysis and algebra already checked, so a new proof builds on them.

## How AI laboratories use it

A language model is good at proposing proofs and bad at knowing whether they are right. Lean is the opposite. The laboratories put the two in a loop: the model proposes a proof, Lean checks it, and if Lean rejects it the model sees the error and tries again. Only a proof Lean accepts counts.

- Google DeepMind's AlphaProof worked this way at the 2024 International Mathematical Olympiad, reaching silver-medal standard with proofs in Lean (published in *Nature*, 2025).
- Harmonic's Aristotle reported gold-medal-level results on the 2025 problems, with the Lean proofs published.
- In 2026 DeepMind reported a Lean-based agent resolving 9 of 353 open Erdős problems it attempted.

The papers here use the same loop, with a general-purpose model (Claude) writing the Lean.

## Why this is sound

The model that writes the proof does not need to be trusted, because it is not the judge. A wrong proof, a guessed step or an invented lemma is rejected by the checker. What has to be trusted is small and fixed:

1. Lean's checking core, which is short, public and has independent re-implementations;
2. three standard axioms of classical mathematics;
3. that the *statement* says what we think it says.

Every numbered result in the papers is listed in the repository with its exact Lean text, so the third item can be read and judged directly.

## What it does not tell you

This is the important part.

- **Lean proves the model, not the material.** A theorem says: *if* creep follows this law and the bars strain together, *then* this bound holds. It says nothing about whether carburised 316H obeys the law. That is an engineering question.
- **A theorem is only as good as its statement.** If an assumption is too strong, the theorem is true and useless. If a definition is subtly wrong, the theorem is true about the wrong thing. Lean cannot detect either. Each statement was tested numerically and reviewed, but this is where an expert eye is most valuable.
- **Computer algebra and numerical solvers are not proofs.** They are used to find results and to test them outside the theorem's assumptions. Their output is labelled as computed or observed, never as proved.
- **Not every claim has a Lean proof.** Some corollaries are proved by hand in the paper, and everything drawn from test data is inference. Each claim is labelled with its kind of evidence.
- **The data are thin.** The layer properties rest on few tests and were inferred through a uniform-layer model.
- **Novelty is not established.** R5, R6 and R66 and internal reports were not available. "New" means "not found in the open literature searched".

## Where engineering judgement sits

At three places, marked orange in the picture: choosing the model and its assumptions, reading whether the formal statement matches the engineering meaning, and deciding whether the result matters for plant. The method makes the mathematics between those points reliable. It does not replace them.
