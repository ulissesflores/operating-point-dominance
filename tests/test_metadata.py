# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Packaging-metadata invariants: the package version is the same in every file.

Purpose
-------
The version is written in four places. A release that bumps three of them ships a Zenodo deposit
displaying the wrong version, and a deposit is immutable. This test makes the release checklist
self-enforcing.

Inputs
------
``CITATION.cff``, ``pyproject.toml``, ``.zenodo.json`` and ``codemeta.json``.

Outputs
-------
Pass/fail.

How to run
----------
``python -m pytest tests/test_metadata.py -q``.

Status
------
Registered check; independent of the sealed run.

Author
------
Carlos Ulisses Flores (Codex Hash Ltda.), ORCID 0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/operating-point-dominance
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _versions() -> dict[str, str]:
    """Collect the package version declared in each metadata file.

    Returns
    -------
    dict[str, str]
        Mapping from file name to the version string it declares.

    """
    cff = re.search(
        r'^version:\s*"?([^"\n]+)"?\s*$', (ROOT / "CITATION.cff").read_text(encoding="utf-8"), re.M
    )
    pyproject = re.search(
        r'^version\s*=\s*"([^"]+)"', (ROOT / "pyproject.toml").read_text(encoding="utf-8"), re.M
    )
    assert cff and pyproject
    return {
        "CITATION.cff": cff.group(1).strip(),
        "pyproject.toml": pyproject.group(1),
        ".zenodo.json": json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))["version"],
        "codemeta.json": json.loads((ROOT / "codemeta.json").read_text(encoding="utf-8"))[
            "version"
        ],
    }


def test_version_is_the_same_everywhere():
    """The version is identical in CITATION.cff, pyproject.toml, .zenodo.json and codemeta.json."""
    v = _versions()
    assert len(set(v.values())) == 1, f"versions differ across metadata files: {v}"
