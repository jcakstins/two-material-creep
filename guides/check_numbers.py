"""List the numbers in a guide that do not appear in the text of its paper.

    python check_numbers.py part-3.md ../papers/layer-damage/part-3-layer-damage.pdf

A guide quotes its paper and must not drift from it. Every number in the guide is looked up in
the text of the paper's PDF (read with pdftotext). What is listed is either a slip to correct
or a number that belongs to the guide alone, such as a worked illustration or a section
number: each one listed is to be looked at by a person.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

NUMBER = re.compile(r"(?<![\w.])\d+(?:[.,]\d+)?(?![\w]|\.\d)")

guide, paper = Path(sys.argv[1]), Path(sys.argv[2])
printed = subprocess.run(
    ["pdftotext", "-layout", str(paper), "-"], capture_output=True, text=True, check=True
).stdout
known = set(NUMBER.findall(printed.replace("\u2212", "-")))
body = guide.read_text(encoding="utf-8").partition("\n---\n")[2]
missing: dict[str, list[int]] = {}
for number, line in (
    (m.group(0), body.count("\n", 0, m.start()) + 1) for m in NUMBER.finditer(body)
):
    if number not in known and len(number) > 1:
        missing.setdefault(number, []).append(line)
for number, lines in sorted(missing.items(), key=lambda item: item[1]):
    print(f"{number:>10}  body line {', '.join(map(str, lines))}")
print(f"{len(missing)} numbers of the guide are not in the paper")
