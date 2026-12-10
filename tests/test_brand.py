# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Every number drawn on the README artwork is a number of the paper, and the artwork exists.

Purpose
-------
``assets/brand/make_brand.py`` draws the banner, the finding cards and the results chart in
five languages and two themes. The text of an SVG is converted to outlines, so the numbers
cannot be read back from the files; the script instead builds every drawn string with one
function (``numbers``), and this module checks those strings. Three checks, none of which
needs the drawing library: (1) each drawn string is one of the strings the paper prints for
that number in the matching locale (decimal point for en and he, comma for pt-BR, es and it),
(2) each drawn string equals the committed output value rendered in the shape of the drawn
text, and (3) the 30 SVG files and the 2 lockup PNG files exist. A fourth check regenerates
the artwork in a temporary directory, twice, and compares the files with each other and with
the committed ones; it is skipped when matplotlib 3.11 or newer (libraqm) is not installed.
``docs/findings.md`` is checked against the same values.

Inputs
------
``paper_numbers.json``, the committed outputs it names, ``assets/brand/`` and
``docs/findings.md``. No dataset is needed.

Outputs
-------
Pass/fail per number, per language and per file.

How to run
----------
``python -m pytest tests/test_brand.py -q``.

Status
------
Registered for the sealed outputs; section 6.7 values come from the post hoc arm outside
the sealed 2026-07-04 protocol.

Author
------
Carlos Ulisses Flores (Codex Hash Ltda.), ORCID 0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/operating-point-dominance
"""

import hashlib
import importlib.util
import json
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import verify_paper_numbers as vpn  # noqa: E402

BRAND_DIR = ROOT / "assets" / "brand"
_SPEC = importlib.util.spec_from_file_location("make_brand", BRAND_DIR / "make_brand.py")
brand = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(brand)

ENTRIES = {entry["id"]: entry for entry in vpn.load_document()["numbers"]}
LOCALE = {"en": "en", "he": "en", "pt-BR": "pt", "es": "pt", "it": "pt"}
CASES = [pytest.param(lg, i, id=f"{lg}|{i}") for lg in brand.LANGS for i in brand.ART_IDS]

# values restated in docs/findings.md that are not drawn on the artwork: id -> decimals
EXTRA_FOR_FINDINGS = {
    "lr.f1_unc": 3,
    "auc.mlp_pr_test": 3,
    "auc.lr_pr_test": 3,
    "ms.f1_mean": 3,
    "ms.f1_std": 3,
    "ms.n_mlp_beats_lr": 0,
    "nw.n_mlp_beats_f1": 0,
    "dF1.censored": 3,
}

# Values that findings.md states but the paper no longer prints (it points to the output file
# instead): read from the output.
_NOWEIGHT = json.loads((ROOT / "output" / "v120" / "noweight_arm.json").read_text(encoding="utf-8"))
EXTRA_FROM_OUTPUT = {
    "no-weight MLP test AUC-PR": _NOWEIGHT["mlp_noweight"]["auc_pr_test"],
    "no-weight LR test AUC-PR": _NOWEIGHT["lr_noweight"]["auc_pr_test"],
}


def _with_zero(text):
    """Return a drawn string in the style of the README text, with the leading zero.

    Parameters
    ----------
    text : str
        A string such as ``-.007`` or ``+.545`` (no leading zero, as the paper prints it).

    Returns
    -------
    str
        The same number with ``0`` before a bare decimal point, for example ``-0.007``.
    """
    return re.sub(r"(?<!\d)\.(\d)", r"0.\1", text)


def test_the_art_ids_exist_in_paper_numbers():
    """Every id the artwork reads is an entry of ``paper_numbers.json``."""
    assert set(brand.ART_IDS) <= set(ENTRIES)


@pytest.mark.parametrize("lang,number_id", CASES)
def test_drawn_number_is_printed_in_the_paper(lang, number_id):
    """A drawn number is one of the strings the paper prints, in the locale of the language.

    Parameters
    ----------
    lang : str
        README language code.
    number_id : str
        Identifier in ``paper_numbers.json``.
    """
    drawn = brand.numbers(lang)[number_id]
    locale = LOCALE[lang]
    printed = {o["printed"] for o in ENTRIES[number_id]["occurrences"] if o["locale"] == locale}
    assert drawn in printed, f"{lang} {number_id}: drew {drawn!r}, paper prints {sorted(printed)}"


@pytest.mark.parametrize("lang,number_id", CASES)
def test_drawn_number_equals_the_output_value(lang, number_id):
    """A drawn number equals the committed output value rendered in the shape of the drawn text.

    Parameters
    ----------
    lang : str
        README language code.
    number_id : str
        Identifier in ``paper_numbers.json``.
    """
    drawn = brand.numbers(lang)[number_id]
    locale = LOCALE[lang]
    value = vpn.evaluate(ENTRIES[number_id])
    assert vpn.render(value, vpn.shape_of(drawn, locale), locale) == drawn


def test_values_come_from_the_paper_numbers_file():
    """The values the script reads are the ones ``paper_numbers.json`` records."""
    values = brand.load_values()
    assert values == {i: ENTRIES[i]["value_at_generation"] for i in brand.ART_IDS}


def test_every_piece_exists_in_every_language_and_theme():
    """The 30 SVG and the 2 lockup PNG files exist, the SVG parse and the PNG are PNG."""
    names = brand.expected_files()
    assert len(names) == 32
    for name in names:
        path = BRAND_DIR / name
        assert path.is_file() and path.stat().st_size > 0, f"missing {name}"
        if name.endswith(".svg"):
            assert ET.parse(path).getroot().tag.endswith("svg"), name
        else:
            assert path.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n", name


def test_dark_lockup_keeps_the_shape_of_the_light_one():
    """The dark lockup has the size and transparency of the original light mark."""
    image = pytest.importorskip("PIL.Image")

    light = image.open(BRAND_DIR / "lab-lockup-light.png").convert("RGBA")
    dark = image.open(BRAND_DIR / "lab-lockup-dark.png").convert("RGBA")
    assert light.size == dark.size
    assert light.getchannel("A").tobytes() == dark.getchannel("A").tobytes()


def test_findings_page_states_the_numbers_of_the_paper():
    """``docs/findings.md`` restates the drawn numbers, and a few more, as the paper has them."""
    text = (ROOT / "docs" / "findings.md").read_text(encoding="utf-8")
    skip = {"grid.default", "split.test", "pos.test"}
    for number_id in brand.ART_IDS:
        if number_id in skip:
            continue
        shown = _with_zero(brand.numbers("en")[number_id])
        assert shown in text, f"findings.md lacks {number_id} = {shown}"
    for number_id, decimals in EXTRA_FOR_FINDINGS.items():
        spec = (decimals, number_id == "dF1.censored", False, False)
        shown = _with_zero(brand.fmt(ENTRIES[number_id]["value_at_generation"], spec, False))
        assert shown in text, f"findings.md lacks {number_id} = {shown}"
    for label, value in EXTRA_FROM_OUTPUT.items():
        shown = f"{value:.3f}"
        assert shown in text, f"findings.md lacks {label} = {shown}"


def _digests(folder):
    """Return the SHA-256 of every SVG file of a folder, by file name.

    Parameters
    ----------
    folder : pathlib.Path
        Folder with the SVG files.

    Returns
    -------
    dict
        File name -> hexadecimal digest.
    """
    return {
        p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(folder.glob("*.svg"))
    }


def test_regeneration_is_deterministic_and_matches_the_committed_files(tmp_path, monkeypatch):
    """Drawing twice gives identical SVG files, equal to the committed ones.

    Skipped when matplotlib 3.11 or newer with libraqm (needed for Hebrew) is not installed.
    The drawing runs in temporary folders; the repository is not written.

    Parameters
    ----------
    tmp_path : pathlib.Path
        Temporary directory provided by pytest.
    monkeypatch : pytest.MonkeyPatch
        Used to redirect the output folder of the script.
    """
    pytest.importorskip("matplotlib")
    if not hasattr(brand.matplotlib.ft2font, "__libraqm_version__"):
        pytest.skip("matplotlib >= 3.11 (libraqm) is not installed")
    runs = []
    for k in range(2):
        folder = tmp_path / f"run{k}"
        folder.mkdir()
        shutil.copy(BRAND_DIR / "lab-lockup-light.png", folder / "lab-lockup-light.png")
        monkeypatch.setattr(brand, "OUT", folder)
        brand.main()
        runs.append(_digests(folder))
    assert runs[0] == runs[1], "two runs differ"
    assert runs[0] == _digests(BRAND_DIR), "committed artwork differs from the script output"
