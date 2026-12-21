"""The paper's numbered results.

They are declared once, in the order they appear: first the results that are known, which the
setting states in a line or two with their sources, then the three that carry the paper's two
observations. From that one list come the numbers ("Proposition 5"), the statement blocks,
and the list in Appendix B that ties each result to the Lean statements behind it. The build
stops if a Lean statement is cited that does not exist or is not proved, or if a statement of
the Lean development is cited nowhere.
"""

from __future__ import annotations

from dataclasses import dataclass

from sources import Statement


@dataclass(frozen=True)
class Result:
    key: str
    kind: str  # "Proposition" or "Corollary"
    title: str
    lean: tuple[str, ...]  # IDs of the Lean statements it rests on; empty if derived by hand
    by_hand: str = ""  # what, if anything, is derived in the paper and not in Lean
    standing: str = "new"  # "setting": known, stated with its sources; or "new"

    def __post_init__(self) -> None:
        if self.standing not in ("setting", "new"):
            raise ValueError(f"{self.key}: standing is 'setting' or 'new'")


# In order of appearance. Section 2 states the known results; Section 3 states and proves the
# observations.
DECLARED = (
    Result(
        "closed-ends",
        "Proposition",
        "Closed ends",
        ("C1",),
        standing="setting",
    ),
    Result(
        "surface-strain",
        "Proposition",
        "The strain rate at every depth",
        ("C2",),
        "Lean proves $abs(b u(b) - r u(r)) <= M (b^2 - r^2) \\/ 2$ for a displacement $u$ "
        "whose radial and hoop strains sum to within $M$ of zero. Its use for rates in the "
        "steady state, where $M = 0$, and the factor $2 \\/ sqrt(3)$ in @eq:record are "
        "checked by computer algebra.",
        standing="setting",
    ),
    Result(
        "steady",
        "Proposition",
        "The steady state of a graded wall",
        ("C5", "C6"),
        "Lean takes the form $c kappa (r) r^(-2 \\/ n)$ of the stress as a hypothesis and "
        "proves @eq:steady and the share $w_j$ of a ring from it. That this stress gives the "
        "creep rate $c^n \\/ r^2$ is checked by computer algebra.",
        standing="setting",
    ),
    Result(
        "uniform",
        "Corollary",
        "The equivalent uniform layer in a tube",
        (),
        "The sum over rings is the integral of {steady} cut at the ring edges, done by hand. "
        "With the shares $w_j$ the statements G1 and G2 of Part II [@cakstins2026b] and D5 "
        "of Part III [@cakstins2026c] apply as they stand: they are proved in Lean for any "
        "positive shares.",
        standing="setting",
    ),
    Result(
        "stress-state",
        "Proposition",
        "The stress state at a free surface",
        ("C3", "C4"),
        "Lean proves @eq:state, and @eq:factor for Spindler's form. That any other factor of "
        "the two stress ratios is likewise one number at a free surface follows from "
        "@eq:state without further proof.",
    ),
    Result(
        "layer-triaxiality",
        "Proposition",
        "A layer does not raise the triaxiality within itself",
        ("C7",),
        "Lean proves the inequality in the form $sigma_r (r) <= -n c kappa (r) "
        "(r^(-2 \\/ n) - b^(-2 \\/ n)) \\/ sqrt(3)$. The division by the stress, and the "
        "case of equality, are checked by computer algebra.",
    ),
    Result(
        "surface-damage",
        "Corollary",
        "Damage at the surface",
        (),
        "A division of the creep rate of {steady} by the ductility of {stress_state}, "
        "checked by computer algebra and not in Lean.",
    ),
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

    def standing(self, standing: str) -> list[Result]:
        """The supporting results ("setting") or the findings ("new"), in order."""
        return [result for result in self if result.standing == standing]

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
        """A known result as one paragraph: its number and title, the statement with its
        sources, and the Lean statements that check it here."""
        _, result = self._results[key]
        tail = f"*[Lean: {self.lean(key)}]*" if result.lean else "*[See Appendix B]*"
        return f"**{self.name(key)} ({result.title}).** {' '.join(sentence.split())} {tail}"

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
