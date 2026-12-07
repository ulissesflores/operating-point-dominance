# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Check the numbers printed in the paper that have an output key against the outputs.

Purpose
-------
``paper_numbers.json`` lists the numbers of the two v1.2.0 editions (English and Brazilian
Portuguese) that have an output key, with the script, output file and key that produce each,
and the SHA-256 of that script and output. Numbers with no output key (constants of
``configs/run.json``, figures quoted from the literature, readings of curves, rounded
statements, values of the archival notebook) are not covered. This module offers the two
checks the file makes possible: (a) the hashes of scripts and outputs still match, and (b)
each printed value equals the output value once the latter is rendered in the same shape
(decimals, percent, sign, thousands separator, omitted leading zero, exponent, comma or
point).

Inputs
------
``paper_numbers.json`` and the files it names (``output/*.json``, ``output/tables/*.csv``,
``output/v120/noweight_arm.json``, the scripts and the archival notebook).

Outputs
-------
A report on standard output and exit status 0 (all checks pass) or 1.

How to run
----------
``python verify_paper_numbers.py`` checks hashes and printed values without any dataset.
``python verify_paper_numbers.py --rerun`` only prints the commands that regenerate the
outputs (they need ``data/creditcard.csv`` and about 40 minutes of CPU, and a re-run
rewrites sealed figure files), it never runs them.

Status
------
Registered for the sealed outputs; the section 6.7 values come from the post hoc arm
outside the sealed 2026-07-04 protocol.

Author
------
Carlos Ulisses Flores (Codex Hash Ltda.), ORCID 0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/operating-point-dominance
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NUMBERS = ROOT / "paper_numbers.json"
SUPERSCRIPT = "⁰¹²³⁴⁵⁶⁷⁸⁹"
SAFE = {
    "int": int,
    "round": round,
    "abs": abs,
    "min": min,
    "max": max,
    "sum": sum,
    "len": len,
    "log": math.log,
    "sqrt": math.sqrt,
}
_SEGMENT = re.compile(r"([^/\[\]]*)((?:\[[^\]]*\])*)")
_CACHE: dict[str, object] = {}

RERUN_COMMANDS = (
    "python scripts/get_data.py                      # data/creditcard.csv, hash-checked",
    "python scripts/run_experiment.py                # output/results.json and output/tables/",
    "python scripts/verify_original_priorshift_bug.py  # output/priorshift_bug_verification.json",
    "python scripts/multiseed_mlp.py --n-seeds 20    # output/multiseed_mlp.json (~25 min CPU)",
    "python scripts/v120/noweight_arm.py             # output/v120/noweight_arm.json (~10 min CPU)",
)


def sha256_file(path: Path) -> str:
    """Return the SHA-256 hex digest of a file.

    Parameters
    ----------
    path : Path
        File to hash.

    Returns
    -------
    str
        Lower-case hexadecimal digest.
    """
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_document() -> dict:
    """Load ``paper_numbers.json``.

    Returns
    -------
    dict
        The parsed document.
    """
    return json.loads(NUMBERS.read_text(encoding="utf-8"))


def _load(relative: str) -> object:
    """Load (and cache) a JSON or CSV output named relative to the repository root."""
    if relative not in _CACHE:
        path = ROOT / relative
        if relative.endswith(".csv"):
            with path.open(encoding="utf-8", newline="") as handle:
                _CACHE[relative] = list(csv.DictReader(handle))
        else:
            _CACHE[relative] = json.loads(path.read_text(encoding="utf-8"))
    return _CACHE[relative]


def resolve(relative: str, key: str) -> object:
    """Follow a key path inside an output file.

    The path syntax is ``a/b[0]/c[model=NAME]``: ``/`` separates dictionary keys,
    ``[n]`` indexes a list and ``[field=value]`` picks the list element whose field
    equals the value. An empty key returns the whole file content.

    Parameters
    ----------
    relative : str
        Output file, relative to the repository root.
    key : str
        Key path inside the file.

    Returns
    -------
    object
        The value found at the key.
    """
    node = _load(relative)
    for segment in key.split("/") if key else []:
        match = _SEGMENT.fullmatch(segment)
        name = match.group(1)
        if name:
            node = node[name]
        for selector in re.findall(r"\[([^\]]*)\]", match.group(2)):
            if re.fullmatch(r"-?\d+", selector):
                node = node[int(selector)]
            else:
                field, _, wanted = selector.partition("=")
                node = next(item for item in node if str(item[field]) == wanted)
    return node


def evaluate(entry: dict) -> object:
    """Compute the value of one entry of ``paper_numbers.json`` from the outputs.

    Parameters
    ----------
    entry : dict
        One element of the ``numbers`` list.

    Returns
    -------
    object
        A float for numeric entries, a string for hash and version entries.
    """
    if entry["kind"] == "filehash":
        return sha256_file(ROOT / entry["inputs"][0]["file"])
    names = {}
    for item in entry["inputs"]:
        value = resolve(item["file"], item["key"])
        if isinstance(value, str):
            try:
                value = float(value)
            except ValueError:
                pass
        names[item["name"]] = value
    if entry["kind"] == "string":
        return names["a"]
    return eval(entry["expr"], {"__builtins__": {}, **SAFE, **names})  # noqa: S307


def shape_of(printed: str, locale: str) -> dict:
    """Describe how a number is printed, so the output value can be rendered alike.

    Parameters
    ----------
    printed : str
        The value as printed in the paper, for example ``−,007`` or ``99.98%``.
    locale : str
        ``"en"`` (point decimal, comma thousands) or ``"pt"`` (the reverse).

    Returns
    -------
    dict
        Decimals, percent flag, explicit plus sign, leading zero, exponent and thousands.
    """
    text = printed.replace("−", "-")
    exponent = None
    sci = re.search(r"[×x]10([⁻" + SUPERSCRIPT + r"]+)$", text)
    if sci:
        digits = sci.group(1)
        for i, char in enumerate(SUPERSCRIPT):
            digits = digits.replace(char, str(i))
        exponent = int(digits.replace("⁻", "-"))
        text = text[: sci.start()].strip()
    percent = text.endswith("%")
    text = text.rstrip("%")
    plus = text.startswith("+")
    body = text.lstrip("+-")
    decimal_sep, thousands_sep = (".", ",") if locale == "en" else (",", ".")
    thousands = bool(re.fullmatch(r"\d{1,3}(" + re.escape(thousands_sep) + r"\d{3})+", body))
    if thousands:
        decimals = 0
    else:
        decimals = len(body.split(decimal_sep)[1]) if decimal_sep in body else 0
    return {
        "decimals": decimals,
        "percent": percent,
        "plus": plus,
        "lead0": body.startswith("0" + decimal_sep),
        "exponent": exponent,
        "thousands": thousands,
    }


def render(value: float, shape: dict, locale: str) -> str:
    """Render a number in a given printed shape (round half up, as the paper does).

    Parameters
    ----------
    value : float
        Value read or computed from the output files.
    shape : dict
        Result of :func:`shape_of`.
    locale : str
        ``"en"`` or ``"pt"``.

    Returns
    -------
    str
        The string the paper would print for this value in this shape.
    """
    number = Decimal(repr(round(float(value), 12)))
    if shape["percent"]:
        number = number.scaleb(2)
    if shape["exponent"] is not None:
        number = number.scaleb(-shape["exponent"])
    number = number.quantize(Decimal(1).scaleb(-shape["decimals"]), rounding=ROUND_HALF_UP)
    negative = number < 0
    text = f"{abs(number):f}"
    if shape["thousands"]:
        text = f"{int(text):,}".replace(",", "," if locale == "en" else ".")
    else:
        if locale == "pt":
            text = text.replace(".", ",")
        if not shape["lead0"] and abs(number) < 1:
            text = text.replace("0.", ".", 1).replace("0,", ",", 1)
    if shape["exponent"] is not None:
        exp = str(shape["exponent"])
        text += "×10" + "".join("⁻" if c == "-" else SUPERSCRIPT[int(c)] for c in exp)
    if shape["percent"]:
        text += "%"
    sign = "−" if negative else ("+" if shape["plus"] else "")
    return sign + text


def printed_matches(entry: dict, occurrence: dict) -> tuple[bool, str]:
    """Check one printed occurrence against the output value.

    Parameters
    ----------
    entry : dict
        The number entry (source, key, expression).
    occurrence : dict
        One printed occurrence (edition, section, locale, printed value).

    Returns
    -------
    tuple of (bool, str)
        Whether the rendering equals the printed text, and the rendered text.
    """
    value = evaluate(entry)
    printed = occurrence["printed"]
    if entry["kind"] in ("string", "filehash"):
        return value == printed, str(value)
    rendered = render(value, shape_of(printed, occurrence["locale"]), occurrence["locale"])
    return rendered == printed.replace("-", "−", 1) if printed[
        :1
    ] == "-" else rendered == printed, rendered


def check_hashes(document: dict) -> list[str]:
    """Compare the recorded SHA-256 of every script and output with the files on disk.

    Parameters
    ----------
    document : dict
        The parsed ``paper_numbers.json``.

    Returns
    -------
    list of str
        One message per mismatch or missing file (empty when everything matches).
    """
    problems = []
    for relative, expected in document["sha256"].items():
        path = ROOT / relative
        if not path.is_file():
            problems.append(f"missing: {relative}")
        elif sha256_file(path) != expected:
            problems.append(f"hash differs: {relative}")
    return problems


def check_numbers(document: dict) -> list[str]:
    """Check every printed occurrence of every number.

    Parameters
    ----------
    document : dict
        The parsed ``paper_numbers.json``.

    Returns
    -------
    list of str
        One message per printed value that does not match its output.
    """
    problems = []
    for entry in document["numbers"]:
        for occurrence in entry["occurrences"]:
            ok, rendered = printed_matches(entry, occurrence)
            if not ok:
                where = f"{occurrence['edition']}:{occurrence['section']}"
                problems.append(
                    f"{entry['id']} [{where}] printed {occurrence['printed']!r}, "
                    f"output gives {rendered!r}"
                )
    return problems


def main(argv: list[str] | None = None) -> int:
    """Run the hash and number checks, or print the re-run commands.

    Parameters
    ----------
    argv : list of str, optional
        Command-line arguments (defaults to ``sys.argv``).

    Returns
    -------
    int
        0 when every check passes, 1 otherwise.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--rerun",
        action="store_true",
        help="print the commands that regenerate the outputs (never runs them)",
    )
    args = parser.parse_args(argv)
    if args.rerun:
        print("Regenerating the outputs needs data/creditcard.csv and rewrites sealed figures:")
        print("\n".join(f"  {line}" for line in RERUN_COMMANDS))
        return 0
    document = load_document()
    problems = check_hashes(document) + check_numbers(document)
    total = sum(len(entry["occurrences"]) for entry in document["numbers"])
    print(
        f"[hashes] {len(document['sha256'])} files; [numbers] {len(document['numbers'])} entries, "
        f"{total} printed values"
    )
    for line in problems:
        print("  FAILED", line)
    print("[OK] every mapped number matches its output" if not problems else "[FAIL]")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
