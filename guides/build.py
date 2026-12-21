"""Typeset one reader's guide from its Markdown source.

    python build.py part-3.md ../papers/layer-damage

writes part-3-guide.pdf beside the source, and plain/part-3-guide.md, the same text with the
figures and call-outs reduced to ordinary Markdown for reading where the PDF is not to hand.

A guide adds no results to its paper. Its text is ordinary Markdown, in which `$...$` is
mathematics in typst's notation as in the papers, with four additions:

    title: ...            a header of `key: value` lines, closed by a line of three dashes
    ::: note A title      a call-out, closed by a line of three colons
    ::: figure name       a figure of the paper, by the name of its function in the paper's
                          figures.py; the lines up to the closing colons are the caption
    ::: equation          a displayed equation in typst's notation, closed the same way

The second argument is the directory of the paper the guide explains: its figures, its stored
results and the look of the series are taken from there, so a figure in a guide is the figure
of the paper.
"""

from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
FENCE = re.compile(r"^::: (note|figure|equation)(?: (.+))?$")


def parse(source: str) -> tuple[dict[str, str], list[tuple[str, str, str]]]:
    """The header of a guide and its body as (kind, argument, text) pieces, where kind is
    "text", "note", "figure" or "equation"."""
    head, _, body = source.partition("\n---\n")
    header = dict(line.split(": ", 1) for line in head.strip().splitlines())
    pieces, kind, argument, lines = [], "text", "", []
    for line in body.splitlines():
        opening = FENCE.match(line)
        if opening and kind == "text":
            pieces.append(("text", "", "\n".join(lines)))
            kind, argument, lines = opening[1], (opening[2] or "").strip(), []
        elif line.strip() == ":::" and kind != "text":
            pieces.append((kind, argument, "\n".join(lines)))
            kind, argument, lines = "text", "", []
        else:
            lines.append(line)
    assert kind == "text", f"a ::: {kind} block is not closed"
    pieces.append(("text", "", "\n".join(lines)))
    return header, [piece for piece in pieces if piece[2].strip() or piece[0] == "figure"]


GREEK = {
    "alpha": "α", "beta": "β", "delta": "δ", "Delta": "Δ", "epsilon": "ε", "theta": "θ",
    "kappa": "κ", "lambda": "λ", "nu": "ν", "pi": "π", "rho": "ρ", "sigma": "σ", "tau": "τ",
    "phi": "φ", "Phi": "Φ", "omega": "ω", "infinity": "∞", "integral": "∫", "sum": "Σ",
    "prop": "∝", "approx": "≈", "times": "×", "square": "∎", "dif": "d", "quad": "  ",
}  # fmt: skip
ACCENTS = {"dot": "\u0307", "overline": "\u0304"}
CALL = re.compile(r"\b(abs|sqrt|dot|overline|underbrace)\(")
NAME = re.compile(r"(?<![A-Za-z\"])[A-Za-z]+(?![A-Za-z\"])")


def readable(maths: str) -> str:
    """Mathematics in typst's notation as plain text with Unicode symbols, for the Markdown
    copy of a guide. It is a transliteration for reading, not a parser: what it does not
    know it leaves as written."""
    text = NAME.sub(lambda m: GREEK.get(m[0], m[0]), maths)
    text = calls(text)
    for typst, plain_text in [("<=", "≤"), (">=", "≥"), ("->", "→"), ("\\/", "/"), ('"', "")]:
        text = text.replace(typst, plain_text)
    return re.sub(r" dot ", " · ", text)


def calls(text: str) -> str:
    """Rewrite abs(..), sqrt(..), dot(..), overline(..) and underbrace(.., ..), innermost
    first, matching each opening bracket with its own closing one."""
    opening = CALL.search(text)
    if not opening:
        return text
    depth, end = 1, opening.end()
    while depth and end < len(text):
        depth += {"(": 1, ")": -1}.get(text[end], 0)
        end += 1
    name, inner = opening[1], calls(text[opening.end() : end - 1])
    if name == "abs":
        written = f"|{inner}|"
    elif name == "sqrt":
        written = f"√{inner}" if re.fullmatch(r"\w+", inner) else f"√({inner})"
    elif name == "underbrace":
        body, _, label = inner.rpartition(", ")
        written = f"[{body}]{{= {label}}}"
    elif sum(not unicodedata.combining(character) for character in inner) == 1:
        written = inner + ACCENTS[name]
    else:
        written = f"{'mean' if name == 'overline' else 'd/dt'}({inner})"
    return text[: opening.start()] + written + calls(text[end:])


def in_prose(markdown: str) -> str:
    """Markdown with each `$...$` made readable, code blocks and code spans left alone."""
    parts = re.split(r"(```.*?```|`[^`\n]*`)", markdown, flags=re.DOTALL)
    for index in range(0, len(parts), 2):
        parts[index] = re.sub(r"\$([^$\n]+)\$", lambda m: readable(m[1]), parts[index])
    return "".join(parts)


def plain(header: dict[str, str], pieces: list[tuple[str, str, str]]) -> str:
    """The guide as ordinary Markdown."""
    out = [f"# {header['title']}", "", f"*{header['subtitle']}*", "", header["byline"], ""]
    out += [header["status"], ""]
    for kind, argument, text in pieces:
        if kind == "note":
            quoted = "\n".join(f"> {line}".rstrip() for line in text.strip().splitlines())
            out += [f"> **{argument}**", ">", quoted, ""]
        elif kind == "figure":
            caption = " ".join(text.split())
            out += [f"*Figure, in the PDF of this guide and in the paper: {caption}*", ""]
        elif kind == "equation":
            out += ["```", readable(" ".join(text.split())), "```", ""]
        else:
            out += [text.strip(), ""]
    return in_prose("\n".join(out))


def build(guide: Path, paper: Path):
    sys.path.insert(0, str(paper))
    import tabard as tb

    import figures
    import sources

    header, pieces = parse(guide.read_text(encoding="utf-8"))
    results = sources.load().results if any(kind == "figure" for kind, _, _ in pieces) else {}
    report = tb.Report(
        header["title"],
        subtitle=header["subtitle"],
        date=header["date"],
        brand=tb.Brand.load(sources.KIT).replace({"note": {"text": "text"}}),
        layout="paper",
        section_numbers=True,
    )
    report.place(authors=header["byline"], status=header["status"])
    for kind, argument, text in pieces:
        if kind == "note":
            report.add(tb.note(" ".join(text.split()), kind="info", title=argument))
        elif kind == "figure":
            drawing = getattr(figures, argument)(results)
            report.add(tb.figure(drawing, caption=" ".join(text.split())))
        elif kind == "equation":
            report.add(tb.equation(" ".join(text.split())))
        else:
            report.add(text.strip())
    return report, plain(header, pieces)


if __name__ == "__main__":
    guide, paper = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    report, text = build(guide, paper)
    pdf = guide.with_name(f"{guide.stem}-guide.pdf")
    pages = HERE / "pages"
    for stale in pages.glob(f"{guide.stem}-*.png"):
        stale.unlink()
    problems = report.save(pdf, pages / f"{guide.stem}.png")
    (HERE / "plain").mkdir(exist_ok=True)
    (HERE / "plain" / f"{guide.stem}-guide.md").write_text(text + "\n", encoding="utf-8")
    if problems:
        raise SystemExit("the layout has problems:\n" + "\n".join(str(p) for p in problems))
    print(f"wrote {pdf}")
