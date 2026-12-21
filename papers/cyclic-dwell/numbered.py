"""The paper's numbered results.

They are declared once, in the order they appear: first the two results that are known for a
single material, which the setting states with their sources, then the results of the paper.
From that one list come the numbers ("Proposition 5"), the statement blocks, and the list in
Appendix A that ties each result to the Lean statements behind it. The build stops if a Lean
statement is cited that does not exist or is not proved, or if a statement of the Lean
development is cited nowhere.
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


DECLARED = (
    Result(
        "return-map",
        "Proposition",
        "The next start-of-dwell stress",
        ("K1", "K2"),
        "Lean proves the two cases for the stress of a perfectly plastic slice, written as "
        "the elastic trial stress held within the yield stress.",
        standing="setting",
    ),
    Result(
        "once",
        "Proposition",
        "A slice that never yields in compression",
        ("K4",),
        standing="setting",
    ),
    Result(
        "identity",
        "Proposition",
        "The creep strain of a slice in a dwell with follow-up",
        ("F1", "F2"),
        "Lean takes @eq:follow and the shared strain as the definition of the dwell and "
        "does not derive @eq:follow from a structure in series. Both identities are also "
        "checked by computer algebra.",
    ),
    Result(
        "excess",
        "Corollary",
        "How far a slice can run ahead of the section",
        ("F3", "F4", "F5"),
    ),
    Result(
        "slice-rate",
        "Proposition",
        "Each slice has a follow-up factor of its own",
        ("F6", "F7", "F8", "F9"),
        "Lean proves @eq:rate as a right derivative, and the bounds on it as inequalities "
        "between rates. The factor $Z_i$ is the paper's name for their ratio.",
    ),
    Result(
        "more",
        "Proposition",
        "When a hard slice has more creep strain than the bulk",
        ("H1", "H1a"),
        "Lean proves the general comparison H1 for two creep laws and a factor $q$, and the "
        "Norton case H1a with the hypothesis written as $k^(1 \\/ n) sigma_(0 B) <= "
        "sigma_(0 L)$.",
    ),
    Result(
        "less",
        "Proposition",
        "When it has less",
        ("H2",),
    ),
    Result(
        "crossover",
        "Proposition",
        "When the creep rate of the slice overtakes the bulk's",
        ("H4", "H4a"),
        "Lean proves both for the closed form of Norton relaxation, which statement A4 of "
        "Part I proves to be the solution. That the creep strain is still behind at $t_r$ "
        "follows by integrating the two rates and is not in Lean.",
    ),
    Result(
        "scaled",
        "Corollary",
        "A slice harder by one factor in yield and in creep",
        ("H3", "H3a"),
    ),
    Result(
        "steady",
        "Proposition",
        "The start-of-dwell stress of a hard slice falls from cycle to cycle",
        ("K3",),
        "Lean proves the limit for any sequence that obeys the recurrence of {return_map}, "
        "with the stress drop of a dwell as a function of its start stress. That Norton "
        "relaxation of a fixed length gives such a function follows by hand from its "
        "closed form, which is checked by computer algebra.",
    ),
    Result(
        "steady-cycle",
        "Proposition",
        "The steady cycle of a hard slice",
        ("K5",),
    ),
    Result(
        "regions",
        "Corollary",
        "Where the layer is ahead of the bulk and where it is behind",
        (),
        "It combines Propositions {steady_n}, {more_n} and {less_n} by hand. Lean proves each "
        "of the three; "
        "the combination is not in Lean.",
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

    def number(self, key: str) -> int:
        return self._results[key][0]

    def name(self, key: str) -> str:
        """How the text refers to a result: "Proposition 4"."""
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

    def line(self, key: str, sentence: str) -> str:
        """A known result as one paragraph: its number and title, the statement with its
        sources, and the Lean statements that check it here."""
        _, result = self._results[key]
        tail = f"*[Lean: {self.lean(key)}]*" if result.lean else "*[See Appendix A]*"
        return f"**{self.name(key)} ({result.title}).** {' '.join(sentence.split())} {tail}"

    def by_hand(self, key: str) -> str:
        """What the paper derives for a result without Lean, with the results it names."""
        names = {k.replace("-", "_"): self.name(k) for k in self._results}
        names |= {f"{k.replace('-', '_')}_n": self.number(k) for k in self._results}
        return self._results[key][1].by_hand.format(**names)

    def theorem_names(self, key: str) -> list[tuple[str, str]]:
        """(statement ID, Lean theorem name) for each statement behind a result."""
        return [(sid, self._statements[sid].name) for sid in self._results[key][1].lean]
