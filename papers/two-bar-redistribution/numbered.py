"""The paper's numbered results: lemmas, propositions, theorems and corollaries.

They are declared once, in the order they appear. From that one list come the numbers
("Theorem 4"), the statement blocks, and the
list in Appendix A that ties each result to the Lean statements behind it. The build stops
if a Lean statement is cited that does not exist or is not proved, or if a statement of the
Lean development is cited nowhere.
"""

from __future__ import annotations

from dataclasses import dataclass

from sources import Statement


@dataclass(frozen=True)
class Result:
    key: str
    kind: str  # "Lemma", "Proposition", "Theorem" or "Corollary"
    title: str
    lean: tuple[str, ...]  # IDs of the Lean statements it rests on; empty if derived by hand
    by_hand: str = ""  # what, if anything, is derived in the paper and not in Lean


# In order of appearance. Section 3 of the paper states and proves them.
DECLARED = (
    Result(
        "comparison",
        "Lemma",
        "Comparison principle",
        (),
        "Machine-checked in the earlier project (its statement O1) and used from there.",
    ),
    Result("reduction", "Proposition", "One relaxation equation", ("R1", "R2")),
    Result("one-way", "Theorem", "The stresses move one way", ("S1", "S6", "S7")),
    Result(
        "strain-bound",
        "Theorem",
        "Creep strain stays within one follow-up strain of the steady-state line",
        ("S2",),
    ),
    Result(
        "upper-bound",
        "Theorem",
        "The single-point equation with primary load is an upper bound",
        ("S3", "S4"),
    ),
    Result("partner", "Proposition", "A partner that creeps faster", ("S5",)),
    Result(
        "norton",
        "Proposition",
        "Norton creep: steady state and the matching condition",
        ("N1", "N2", "N3"),
        "Part (iii), the time constant, is derived with the computer-algebra system and "
        "checked against the solver. It is not in Lean.",
    ),
    Result(
        "displacement",
        "Proposition",
        "Displacement control",
        ("N4", "N5"),
        "Part (iii), that the damage of bar 2 falls as the partner creeps faster, is derived "
        "by hand, with the derivative identity checked by the computer-algebra system and the "
        "conclusion checked against the solver. It is not in Lean.",
    ),
    Result(
        "many-bars",
        "Theorem",
        "Many bars: everything stays within the spread of the start",
        ("M1", "M2", "M3"),
    ),
    Result("graded-steady", "Proposition", "Norton creep in many bars", ("M4",)),
    Result(
        "uniform-equivalent",
        "Theorem",
        "The uniform layer that replaces a graded one",
        ("G1", "G2"),
    ),
    Result("other-averages", "Proposition", "Two other averages lie either side", ("G3", "G4")),
)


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
        tail = f"*[Lean: {self.lean(key)}]*" if result.lean else "*[See Appendix A]*"
        body = [" ".join(paragraph.split()) for paragraph in paragraphs]
        body[0] = f"{head} {body[0]}"
        body[-1] = f"{body[-1]} {tail}"
        return "\n>\n".join("> " + paragraph for paragraph in body)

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
