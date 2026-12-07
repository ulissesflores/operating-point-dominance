# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Each printed number that has an output key equals the committed output that produces it.

Purpose
-------
``paper_numbers.json`` maps the printed numbers of the two v1.2.0 editions (English and
Brazilian Portuguese) that have an output key to a script, an output file and a key;
constants of the configuration, quoted literature figures and curve readings are not
covered. One parametrized assertion per printed occurrence renders the output value in the
shape of the printed text (same decimals, percent sign, explicit plus, thousands separator,
omitted leading zero, comma or point) and compares the strings, so rounding, locale and
zero-omission are all checked.

Inputs
------
``paper_numbers.json`` and the committed outputs it names; no dataset is needed. The
dataset hash test is skipped when ``data/creditcard.csv`` is absent.

Outputs
-------
Pass/fail per printed value.

How to run
----------
``python -m pytest tests/test_paper_numbers.py -q``.

Status
------
Registered for the sealed outputs; section 6.7 values come from the post hoc arm outside
the sealed 2026-07-04 protocol.

Author
------
Carlos Ulisses Flores (Codex Hash Ltda.), ORCID 0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/operating-point-dominance
"""

import sys
from collections import defaultdict
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import verify_paper_numbers as vpn  # noqa: E402

DOC = vpn.load_document()
ENTRIES = {entry["id"]: entry for entry in DOC["numbers"]}
CASES = [
    pytest.param(
        entry["id"],
        occ,
        id=f"{entry['id']}|{occ['edition']}|{occ['section'][:12]}|{occ['printed']}",
    )
    for entry in DOC["numbers"]
    for occ in entry["occurrences"]
]


@pytest.mark.parametrize("number_id,occurrence", CASES)
def test_printed_number_matches_output(number_id, occurrence):
    """A printed number equals the committed output value rendered in the printed format.

    Parameters
    ----------
    number_id : str
        Identifier of the entry in ``paper_numbers.json``.
    occurrence : dict
        One printed occurrence: edition, section, locale and printed text.

    """
    ok, rendered = vpn.printed_matches(ENTRIES[number_id], occurrence)
    assert ok, f"{number_id}: printed {occurrence['printed']!r}, output gives {rendered!r}"


def test_hashes_of_scripts_and_outputs_are_unchanged():
    """Scripts and outputs behind the printed numbers still match their recorded hashes."""
    assert vpn.check_hashes(DOC) == []


def test_both_editions_print_the_same_numbers():
    """Every printed number appears in both the English and the Portuguese edition."""
    editions = defaultdict(set)
    for entry in DOC["numbers"]:
        for occ in entry["occurrences"]:
            editions[entry["id"]].add(occ["edition"])
    one_sided = sorted(i for i, eds in editions.items() if eds != {"en", "pt"})
    assert one_sided == [], f"numbers printed in only one edition: {one_sided}"


def test_every_number_has_a_script_and_a_key():
    """Every printed number points to a script, an output file that exists, and a key."""
    for entry in DOC["numbers"]:
        if entry["kind"] == "filehash":
            continue
        assert entry["file"] and entry["inputs"], entry["id"]
        assert entry["script"] or entry["kind"] == "string", entry["id"]
        assert (ROOT / entry["file"]).is_file(), entry["file"]


def test_dataset_hash_printed_in_the_paper_matches_the_local_copy():
    """The dataset hash printed in the paper equals the hash of the local dataset file."""
    data = ROOT / "data" / "creditcard.csv"
    if not data.exists():
        pytest.skip("dataset not downloaded (scripts/get_data.py)")
    printed = {occ["printed"] for occ in ENTRIES["sha.dataset"]["occurrences"]}
    assert printed == {vpn.sha256_file(data)}


def test_rendering_catches_a_wrong_printed_value():
    """The renderer rejects a wrong printed value and accepts the right one in both locales."""
    entry = ENTRIES["mlp.f1_unc"]
    wrong = {"edition": "en", "section": "x", "locale": "en", "printed": ".813"}
    right = {"edition": "en", "section": "x", "locale": "en", "printed": ".812"}
    assert not vpn.printed_matches(entry, wrong)[0]
    assert vpn.printed_matches(entry, right)[0]
    comma = {"edition": "pt", "section": "x", "locale": "pt", "printed": ",812"}
    assert vpn.printed_matches(entry, comma)[0]
    assert not vpn.printed_matches(entry, {**comma, "printed": "0,813"})[0]
