"""The paper's numbered results: a lemma, propositions and theorems.

They are declared once, in the order they appear. Three known results carry the proofs
(Section 2); the three theorems are the paper's claims (Section 3); four more statements of the
same model are known or immediate (Appendix A). From that one list come the numbers
("Theorem 4"), the statement blocks, and the list in Appendix B that ties each result to the
Lean statements behind it. The build stops if a Lean statement is cited that does not exist
or is not proved, or if a statement of the Lean development is cited nowhere.
"""

from __future__ import annotations

from dataclasses import dataclass

from sources import Statement


@dataclass(frozen=True)
class Result:
    key: str
    kind: str  # "Lemma", "Proposition" or "Theorem"
    title: str
    lean: tuple[str, ...]  # IDs of the Lean statements it rests on; empty if derived by hand
    by_hand: str = ""  # what, if anything, is derived in the paper and not in Lean
    # "known": in the literature, or immediate from it. "new": not found in the sources read.
    standing: str = "known"


# In order of appearance.
DECLARED = (
    Result(
        "comparison",
        "Lemma",
        "Comparison principle",
        (),
        "Machine-checked in the earlier project (its statement O1) and used from there.",
    ),
    Result("reduction", "Proposition", "One relaxation equation", ("R1", "R2")),
    Result("one-way", "Proposition", "The stresses move one way", ("S1", "S6", "S7")),
    Result(
        "strain-bound",
        "Theorem",
        "Two bars: creep strain within one follow-up strain of the steady-state line",
        ("S2",),
        standing="new",
    ),
    Result(
        "many-bars",
        "Theorem",
        "Many bars: everything within the spread of the start",
        ("M1", "M2", "M3"),
        standing="new",
    ),
    Result(
        "upper-bound",
        "Theorem",
        "The single-point equation with primary load is an upper bound",
        ("S3", "S4"),
        standing="new",
    ),
    Result("partner", "Proposition", "A partner that creeps faster", ("S5",)),
    Result(
        "norton",
        "Proposition",
        "Norton creep: steady state, matching condition, time constant",
        ("N1", "N2", "N3", "M4"),
        "Part (iii), the time constant, is derived with the computer-algebra system and "
        "checked against the solver. It is not in Lean.",
    ),
    Result(
        "displacement",
        "Proposition",
        "No load",
        ("N4", "N5"),
        "That the damage of bar 2 falls as the partner creeps faster is derived by hand "
        "(Appendix A), with the derivative identity checked by the computer-algebra system "
        "and the conclusion checked against the solver. It is not in Lean.",
    ),
    Result(
        "uniform-equivalent",
        "Proposition",
        "A uniform layer in place of a graded one",
        ("G1", "G2", "G3", "G4"),
    ),
)
assert all(result.standing in ("known", "new") for result in DECLARED)


class Numbered:
    """The declared results with their numbers, checked against Lean's list of statements."""

    def __init__(self, statements: dict[str, Statement]) -> None:
        self._results = {result.key: (index, result) for index, result in enumerate(DECLARED, 1)}
        self._statements = statements
        cited = [sid for result in DECLARED for sid in result.lean]
        unknown = sorted(set(cited) - set(statements))
        unproved = sorted(sid for sid in set(cited) & set(statements) if not statements[sid].proved)
        uncited = sorted(set(statements) - set(cited))
        repeated = sorted({sid for sid in cited if cited.count(sid) > 1})
        problems = [
            f"{what}: {', '.join(ids)}"
            for what, ids in (
                ("cited but not in Lean's list", unknown),
                ("cited but not proved", unproved),
                ("in Lean's list but cited by no result", uncited),
                ("cited by more than one result", repeated),
            )
            if ids
        ]
        if problems:
            raise SystemExit("the paper and the Lean statements disagree. " + "; ".join(problems))

    def __iter__(self):
        return (result for _, result in self._results.values())

    def number(self, key: str) -> int:
        return self._results[key][0]

    def name(self, key: str) -> str:
        """How the text refers to a result: "Theorem 4"."""
        index, result = self._results[key]
        return f"{result.kind} {index}"

    def lean(self, key: str) -> str:
        """The Lean statements behind a result, as the statement block names them."""
        ids = self._results[key][1].lean
        return ", ".join(ids) if ids else "derived by hand"

    def statement(self, key: str, *paragraphs: str) -> str:
        """The statement block: a block quote that opens with the result's number and title
        and closes with the Lean statements that it rests on."""
        _, result = self._results[key]
        head = f"**{self.name(key)} ({result.title}).**"
        tail = f"*[Lean: {self.lean(key)}]*" if result.lean else "*[See Appendix B]*"
        body = [" ".join(paragraph.split()) for paragraph in paragraphs]
        body[0] = f"{head} {body[0]}"
        body[-1] = f"{body[-1]} {tail}"
        return "\n>\n".join("> " + paragraph for paragraph in body)

    def line(self, key: str, sentence: str) -> str:
        """A result stated in running text: its number and title, the sentence, and the Lean
        statements it rests on. For the results that are known or immediate."""
        _, result = self._results[key]
        tail = f" *[Lean: {self.lean(key)}]*" if result.lean else ""
        return f"**{self.name(key)} ({result.title}).** {' '.join(sentence.split())}{tail}"

    def standing(self, key: str) -> str:
        """ "known" for a result that is in the literature or immediate from it, "new" for
        one that was not found in the sources read."""
        return self._results[key][1].standing

    def by_hand(self, key: str) -> str:
        """What the paper derives for a result without Lean, with the results it names."""
        names = {k.replace("-", "_"): self.name(k) for k in self._results}
        return self._results[key][1].by_hand.format(**names)

    def files(self, key: str) -> list[str]:
        """The Lean files that hold a result's statements, in the order of first use."""
        files = [self._statements[sid].file for sid in self._results[key][1].lean]
        return list(dict.fromkeys(files))

    def theorem_names(self, key: str) -> list[tuple[str, str]]:
        """(statement ID, Lean theorem name) for each statement behind a result."""
        return [(sid, self._statements[sid].name) for sid in self._results[key][1].lean]
