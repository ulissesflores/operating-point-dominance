# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Export contract of the published DOCX editions: pagination, keep-together, bibliography.

Purpose
-------
Each edition of the paper (Brazilian Portuguese and English) must obey the same
pagination and keep-together contract. The contract is checked per edition, because a
regression in an edition that CI does not look at is a regression that ships.

Inputs
------
``docs/paper/paper-final.docx`` and ``docs/paper/paper-final-en.docx``. When a DOCX is not
present in the working tree, its tests are skipped.

Outputs
-------
Pass/fail per edition and per rule.

How to run
----------
``python -m pytest tests/test_export.py -q``.

Status
------
Registered checks on the exported documents; independent of the sealed run.

Author
------
Carlos Ulisses Flores (Codex Hash Ltda.), ORCID 0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/operating-point-dominance
"""

import re
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

# (docx, page-break count, figure label) — the PT edition breaks before Resumo,
# Abstract, Introdução, Declarações and Referências; the EN edition has no Resumo, so 4.
EDITIONS = [
    ("paper-final.docx", 5, "Figura"),
    ("paper-final-en.docx", 4, "Figure"),
]


def _docx(name: str) -> Path:
    """Return the path of an exported DOCX edition, skipping the test when it is absent.

    Parameters
    ----------
    name : str
        File name inside ``docs/paper``.

    Returns
    -------
    pathlib.Path
        Existing path of the requested edition.

    """
    path = ROOT / "docs" / "paper" / name
    if not path.exists():
        pytest.skip(f"export not built: {name}")
    return path


def _xml(docx: Path, name: str) -> str:
    """Read one XML part from a DOCX archive.

    Parameters
    ----------
    docx : pathlib.Path
        Path of the DOCX file.
    name : str
        Part name inside the archive, e.g. ``word/document.xml``.

    Returns
    -------
    str
        UTF-8 decoded content of the part.

    """
    with zipfile.ZipFile(docx) as z:
        return z.read(name).decode("utf-8")


@pytest.mark.parametrize("name,breaks,_fig", EDITIONS)
def test_page_breaks_on_headings(name, breaks, _fig):
    """Each edition breaks the page before exactly the headings the layout contract names."""
    assert _xml(_docx(name), "word/document.xml").count("<w:pageBreakBefore/>") == breaks


@pytest.mark.parametrize("name,_breaks,_fig", EDITIONS)
def test_keep_together_applied(name, _breaks, _fig):
    """Captions and table rows carry keep-with-next, so they do not split across pages."""
    doc = _xml(_docx(name), "word/document.xml")
    assert doc.count("<w:keepNext/>") >= 20  # caption labels/texts + table rows


@pytest.mark.parametrize("name,_breaks,_fig", EDITIONS)
def test_bibliography_style_no_bullets(name, _breaks, _fig):
    """The bibliography has the expected entry count, the hanging style and no list numbering."""
    doc = _xml(_docx(name), "word/document.xml")
    head = "Referências" if name == "paper-final.docx" else "References"
    refs = doc[doc.find(head) :]
    assert refs.count('w:val="Bibliography"') == 53  # 52 + self-citation Flores (2026)
    assert "<w:numPr>" not in refs


@pytest.mark.parametrize("name,_breaks,_fig", EDITIONS)
def test_hanging_indent_in_style(name, _breaks, _fig):
    """The bibliography style defines a hanging indent."""
    styles = _xml(_docx(name), "word/styles.xml")
    m = re.search(r'<w:style [^>]*w:styleId="Bibliography".*?</w:style>', styles, re.S)
    assert m and 'w:hanging="720"' in m.group(0)


@pytest.mark.parametrize("name,_breaks,fig", EDITIONS)
def test_figures_numbered_in_mention_order(name, _breaks, fig):
    """Figures are numbered in the order they are first mentioned in the text."""
    text = re.sub(r"<[^>]+>", "", _xml(_docx(name), "word/document.xml"))
    firsts: dict[int, int] = {}
    for m in re.finditer(rf"{fig} (\d+)", text):
        firsts.setdefault(int(m.group(1)), m.start())
    order = sorted(firsts, key=firsts.get)
    assert order == sorted(order), f"{name}: figures out of mention order: {order}"


def test_both_editions_are_shipped():
    """The English edition exists and is not the Portuguese one under another name.

    The Portuguese title may appear in the English edition only inside the references, in
    the self-citation of the 2026 deposit: that deposit has a Portuguese title and is
    immutable, so translating it there would cite a work that does not exist. Outside the
    references it must not appear.
    """
    pt, en = _docx("paper-final.docx"), _docx("paper-final-en.docx")
    assert pt.read_bytes() != en.read_bytes()
    body = _xml(en, "word/document.xml")
    assert "Operating-point dominance in card fraud detection" in body
    before_refs = body[: body.find("References")]
    assert "dominância do ponto de operação" not in before_refs
