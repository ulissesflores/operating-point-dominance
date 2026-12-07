# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Data-integrity gates for the dataset the published run consumed.

Purpose
-------
The file on disk must be byte-identical to the one the original run hashed, and its shape and
prevalence must match what the paper reports.

Inputs
------
``data/creditcard.csv`` (not redistributed; fetch it with ``scripts/get_data.py``) and
``configs/run.json``. Skipped when the dataset is absent.

Outputs
-------
Pass/fail per invariant.

How to run
----------
``python -m pytest tests/test_data.py -q``.

Status
------
Registered checks; independent of the sealed run.

Author
------
Carlos Ulisses Flores (Codex Hash Ltda.), ORCID 0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/operating-point-dominance
"""

import hashlib
import json
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "creditcard.csv"
CFG = json.loads((ROOT / "configs" / "run.json").read_text(encoding="utf-8"))

pytestmark = pytest.mark.skipif(not DATA.exists(), reason="dataset not downloaded")


def test_dataset_sha256_matches_original_run():
    """The dataset on disk is byte-identical to the file the published run hashed."""
    h = hashlib.sha256()
    with DATA.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    assert h.hexdigest() == CFG["dataset"]["sha256_expected"]


def test_dataset_shape_and_prevalence():
    """The dataset has 284,807 rows, 31 columns and 492 frauds (about 0.173%), as reported."""
    df = pd.read_csv(DATA)
    assert df.shape == (284807, 31)
    prev = df["Class"].mean()
    assert 0.0016 < prev < 0.0019  # ~0.173%
    assert int(df["Class"].sum()) == 492


def test_dataset_columns():
    """The column layout is Time, V1-V28, Amount, Class, in that order."""
    df = pd.read_csv(DATA, nrows=5)
    expected = ["Time"] + [f"V{i}" for i in range(1, 29)] + ["Amount", "Class"]
    assert list(df.columns) == expected
