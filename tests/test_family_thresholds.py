# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Lock the post hoc comparison of the threshold gain with the gaps between model families.

Purpose: recompute ``output/supplement/family_thresholds.json`` from the saved scores, tie the
percentile search to the sealed results, and check the numbers that the READMEs print.
Inputs: ``output/scores_test.npz``, ``output/results.json``, the five READMEs. Outputs: none.
How to run: ``pytest tests/test_family_thresholds.py -q``. Status: post hoc, outside the seal.
Author: Carlos Ulisses Flores, ORCID 0000-0002-6034-7765,
https://github.com/ulissesflores/operating-point-dominance
"""

import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest
from sklearn.metrics import precision_recall_curve

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location(
    "family_thresholds", ROOT / "scripts" / "supplement" / "family_thresholds.py"
)
ft = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ft)
SAVED = json.loads(ft.OUT.read_text(encoding="utf-8"))
RESULTS = json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))


def flat(node, path=""):
    """Yield every leaf of a nested dict with its path."""
    for key, value in node.items():
        if isinstance(value, dict):
            yield from flat(value, f"{path}/{key}")
        else:
            yield f"{path}/{key}", value


def test_saved_output_is_the_recomputed_one():
    """The committed JSON equals a fresh computation from the saved scores."""
    assert dict(flat(SAVED)) == pytest.approx(dict(flat(ft.compute())), abs=1e-12)


@pytest.mark.parametrize("model", list(ft.MODELS))
def test_no_validation_score_beats_the_cutoff(model):
    """No distinct validation score gives a higher validation F1 (scikit-learn curve)."""
    z = np.load(ROOT / "output" / "scores_test.npz")
    y = z["y_va"].astype(int)
    precision, recall, _ = precision_recall_curve(y, z[ft.MODELS[model][0]])
    f1 = 2 * precision * recall / np.maximum(precision + recall, 1e-12)
    best = SAVED["models"][model]["every_validation_score"]["validation_f1"]
    assert best == pytest.approx(f1.max(), abs=1e-12)


def test_percentile_search_is_the_sealed_one():
    """The percentile search repeats the test F1 of the sealed run."""
    text = json.dumps(RESULTS)
    for model in ("autoencoder", "isolation_forest"):
        value = SAVED["models"][model]["percentile_grid"]["test_f1"]
        assert repr(value)[:14] in text, model


def test_threshold_gain_exceeds_the_supervised_gap_but_not_the_family_spread():
    """The claim holds for MLP against LR and fails across the four families."""
    gain = SAVED["mlp_threshold_gain"]
    assert gain > 50 * abs(SAVED["gap_mlp_minus_lr"])
    for spread in SAVED["gap_best_minus_worst_family"].values():
        assert spread > gain


@pytest.mark.parametrize("lang", ["", ".pt-BR", ".es", ".it", ".he"])
def test_readmes_print_the_computed_numbers(lang):
    """Each README prints the two full-search F1 values and the two spreads."""
    text = (ROOT / f"README{lang}.md").read_text(encoding="utf-8").replace(",", ".")
    values = [
        SAVED["models"][m]["every_validation_score"]["test_f1"]
        for m in ("autoencoder", "isolation_forest")
    ] + list(SAVED["gap_best_minus_worst_family"].values())
    for value in values:
        assert f"{value:.3f}" in text, (lang, value)


@pytest.mark.parametrize("lang", ["", ".pt-BR", ".es", ".it", ".he"])
def test_isolation_forest_precision_comes_from_the_confusion_matrix(lang):
    """Each README table prints the Isolation Forest precision of the sealed confusion matrix."""
    table = (ROOT / "output/tables/table2_confusion_matrices.csv").read_text(encoding="utf-8")
    row = next(r for r in table.splitlines() if r.startswith("IF_test@F1")).split(",")
    fp, tp = int(row[2]), int(row[4])
    text = (ROOT / f"README{lang}.md").read_text(encoding="utf-8").replace(",", ".")
    line = next(r for r in text.splitlines() if r.startswith("| Isolation Forest"))
    assert line.split("|")[2].strip() == f"{tp / (tp + fp):.3f}"
