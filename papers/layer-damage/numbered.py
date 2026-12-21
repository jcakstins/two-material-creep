"""The paper's numbered results: lemmas, propositions, theorems and corollaries.

They are declared once, in the order they appear. From that one list come the numbers
("Proposition 4"), the statement blocks, and the list in Appendix B that ties each result to
the Lean statements behind it. The build stops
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
    standing: str = "setting"  # "setting": known, or a statement of the model; or "new"


# In order of appearance. The first five are statements of the setting, given in Section 2 in
# a line or two each. The last two, marked "new", carry the two claims of the paper (not found
# in the sources read): each is a few lines of algebra, and what is claimed is the consequence
# drawn from it, not the algebra.
DECLARED = (
    Result("slice-strain", "Proposition", "The creep strain of a slice", ("D1",)),
    Result(
        "measured",
        "Proposition",
        "The specimen records the creep strain of every slice",
        ("D2",),
    ),
    Result("order", "Proposition", "Slices crack in the order of their ductilities", ("D3",)),
    Result(
        "bar-steady",
        "Proposition",
        "The steady state of a round bar is uniaxial",
        ("T1", "T2", "T3"),
        "Lean takes the equal radial and hoop creep rates of T1 as a hypothesis of T2. That "
        "the uniaxial state does creep with those rates is checked by computer algebra.",
    ),
    Result(
        "thin-layer",
        "Proposition",
        "Hoop stress of a thin layer before the steady state",
        ("T4",),
    ),
    Result(
        "service",
        "Corollary",
        "A layer that hardens under load",
        (),
        "The identity is that of {slice_strain}, whose proof uses only the shared strain and so "
        "holds when the creep laws change with time; Lean states it for fixed laws. That the "
        "stress of the layer stays between its start value and its final steady-state value "
        "is proved in Part II for a uniform layer hardened at once (two bars, with the bulk "
        "as the bar that starts above its steady-state stress) and is observed in the solver "
        "for a layer that hardens gradually.",
        "new",
    ),
    Result(
        "stress-modified",
        "Proposition",
        "Stress and damage rate in a graded layer against a uniform one",
        ("D4", "D5"),
        "Lean states the damage rates. The steady-state stresses and the uniform layer with "
        "the same creep rate are those of Part II. The sizes for the published layers are "
        "computed, not proved.",
        "new",
    ),
)
assert all(result.standing in ("setting", "new") for result in DECLARED)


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

    def line(self, key: str, *lines: str) -> str:
        """A statement of the setting in running text: number, title, the statement in a line
        or two, and the Lean statements that it rests on."""
        _, result = self._results[key]
        body = " ".join(" ".join(line.split()) for line in lines)
        return f"**{self.name(key)}** ({result.title}; Lean {self.lean(key)}). {body}"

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
