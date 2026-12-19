"""Where every fact in the paper comes from. Nothing is typed into the text by hand:

numbers             results.json, written by study.py; a few from the results of Part II
statements          docs/statements.md, written by lean/scripts/status.py from
                    Lean's own report of what it has proved
counts of checks    a fresh run of the symbolic derivation and of the unit tests
tool versions       the files that pin them
repository state    git, in the checkout the paper is built from
"""

from __future__ import annotations

import json
import math
import re
import subprocess
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
KIT = HERE.parent / "kit"  # the look of the papers: fonts, colours, page layouts

# The address of the repository. If it is None, the paper says that the repository is
# private while the draft is under review.
REPOSITORY_URL: str | None = "https://github.com/jcakstins/two-material-creep"

# The series these papers belong to, and the name of the document built here. The file name
# says which part it is, so that a downloaded copy identifies itself.
SERIES = "Machine-checked creep mechanics"
PART = "Part III"
PAPER_PDF = "part-3-layer-damage.pdf"

# Paths that a build writes. The commit the paper names is the last one that changed
# anything else, so a paper built from a clean checkout names the sources it was built from
# even after its own PDF is committed on top.
_BUILT = ("papers/*/*.pdf", "papers/*/pages")


@dataclass(frozen=True)
class Statement:
    """One numbered statement of the Lean development."""

    id: str  # "B0"
    name: str  # the Lean theorem, "dwell_mono"
    file: str  # "lean/CreepLean/Topic1/Relaxation.lean"
    proved: bool


@dataclass(frozen=True)
class Repository:
    url: str | None
    commit: str | None  # None outside a git checkout
    modified: bool  # sources differ from that commit


@dataclass(frozen=True)
class Sources:
    results: dict
    earlier: dict  # the stored results of Part II, for the numbers this paper takes from it
    statements: dict[str, Statement]
    versions: dict[str, str]
    checks: int  # steps of the computer-algebra derivation that held just now
    tests: int  # unit tests that passed just now
    repository: Repository


def load() -> Sources:
    return Sources(
        results=json.loads((HERE / "results.json").read_text(encoding="utf-8")),
        earlier=json.loads(
            (HERE.parent / "two-bar-redistribution" / "results.json").read_text(encoding="utf-8")
        ),
        statements=_statements(),
        versions=_versions(),
        checks=_symbolic_steps(),
        tests=_passed([sys.executable, "-m", "pytest"], r"(\d+) passed"),
        repository=_repository(),
    )


def number(value: float | str) -> float:
    """A number from results.json, where infinity is stored as the string "inf"."""
    return math.inf if value == "inf" else float(value)


# The Lean file this part of the series adds. The statements of the earlier files belong to
# Part II and are cited from there.
LEAN_FILES = ("Damage.lean", "RoundBar.lean")


def _statements() -> dict[str, Statement]:
    text = (ROOT / "docs" / "statements.md").read_text(encoding="utf-8")
    entry = re.compile(
        r"^## `(?P<file>[^`]+)`$"
        r"|^### (?P<id>\S+): `(?P<name>\S+)` \((?P<status>proved|\*\*not proved\*\*)\)$",
        re.M,
    )
    statements, file = {}, None
    for match in entry.finditer(text):
        if match["file"]:
            file = match["file"]
        elif Path(file).name in LEAN_FILES:
            statements[match["id"]] = Statement(
                match["id"], match["name"], file, match["status"] == "proved"
            )
    return statements


def _versions() -> dict[str, str]:
    """Tool versions, each read from the file that pins it."""
    toolchain = (ROOT / "lean" / "lean-toolchain").read_text(encoding="utf-8").strip()
    manifest = json.loads((ROOT / "lean" / "lake-manifest.json").read_text(encoding="utf-8"))
    mathlib = next(p for p in manifest["packages"] if p["name"] == "mathlib")
    earlier = next(p for p in manifest["packages"] if p["name"] == "CreepLean")
    lock = tomllib.loads((ROOT / "numerics" / "uv.lock").read_text(encoding="utf-8"))
    packages = {p["name"]: p["version"] for p in lock["package"]}
    return {
        "lean": toolchain.split(":v")[-1],
        "mathlib": mathlib["rev"],
        "creep_lean": earlier["rev"],
        "sympy": packages["sympy"],
        "python": (ROOT / "numerics" / ".python-version").read_text(encoding="utf-8").strip(),
        "scipy": packages["scipy"],
        "numpy": packages["numpy"],
    }


SYMBOLIC = ("symbolic/damage.py", "symbolic/round_bar.py")


def _symbolic_steps() -> int:
    """Run the computer-algebra derivations and return how many of their steps held. The
    build stops if any step fails."""
    steps = 0
    for script in SYMBOLIC:
        run = subprocess.run(
            [sys.executable, script], cwd=ROOT / "numerics", capture_output=True, text=True
        )
        if run.returncode != 0 or "all steps hold" not in run.stdout:
            raise SystemExit(f"{script} failed:\n{run.stdout[-2000:]}{run.stderr[-2000:]}")
        steps += len(re.findall(r"^ok ", run.stdout, re.M))
    return steps


def _passed(command: list[str], count: str) -> int:
    """Run a checker in `numerics/` and return how many checks it reports as passed. The
    build stops if the run fails or if any check did not pass."""
    run = subprocess.run(command, cwd=ROOT / "numerics", capture_output=True, text=True)
    found = re.findall(count, run.stdout)
    if run.returncode != 0 or not found:
        raise SystemExit(f"{' '.join(command)} failed:\n{run.stdout[-2000:]}{run.stderr[-2000:]}")
    last = found[-1]
    passed = int(last[0] if isinstance(last, tuple) else last)
    if isinstance(last, tuple) and int(last[1]) != passed:
        raise SystemExit(f"{' '.join(command)}: only {passed} of {last[1]} checks passed")
    return passed


def _repository() -> Repository:
    def git(*arguments: str) -> str | None:
        run = subprocess.run(["git", *arguments], cwd=ROOT, capture_output=True, text=True)
        return run.stdout.strip() if run.returncode == 0 else None

    sources = [".", *(f":(exclude){path}" for path in _BUILT)]
    commit = git("log", "-1", "--format=%H", "--", *sources)
    modified = bool(git("status", "--porcelain", "--", *sources))
    return Repository(REPOSITORY_URL, commit or None, modified)
