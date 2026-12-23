# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Compare the threshold gain with the gaps between model families, with every cutoff searched.

Purpose
-------
The sealed run picks the Autoencoder and Isolation Forest cutoffs from 80 validation percentiles.
This script reads the saved scores, searches every distinct validation score instead, and sets the
threshold gain of the MLP beside the F1 gaps between the four families under both searches.

Inputs
------
``output/scores_test.npz`` (validation and test scores of the sealed run). Nothing is trained.

Outputs
-------
``output/supplement/family_thresholds.json``.

How to run
----------
``python scripts/supplement/family_thresholds.py``

Status
------
Post hoc, outside the sealed run and outside the paper (version 1.2.1). No sealed file changes.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/operating-point-dominance
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "output" / "supplement" / "family_thresholds.json"
MODELS = {
    "mlp": ("p_va_mlp", "p_te_mlp"),
    "lr": ("p_va_lr", "p_te_lr"),
    "autoencoder": ("err_va_ae", "err_te_ae"),
    "isolation_forest": ("sc_va_if", "sc_te_if"),
}


def f1_at(scores: np.ndarray, y: np.ndarray, threshold: float) -> float:
    """Return the F1 of flagging every score at or above the threshold."""
    flagged = scores >= threshold
    return float(2 * (flagged & (y == 1)).sum() / (flagged.sum() + y.sum()))


def best_cutoff(scores: np.ndarray, y: np.ndarray) -> float:
    """Return the distinct score with the highest F1 on the given labels."""
    order = np.argsort(-scores, kind="stable")
    s, hits = scores[order], np.cumsum(y[order])
    f1 = 2 * hits / (np.arange(1, len(s) + 1) + y.sum())
    last_of_tie = np.r_[s[1:] != s[:-1], True]
    return float(s[np.where(last_of_tie, f1, -1.0).argmax()])


def percentile_cutoff(scores: np.ndarray, y: np.ndarray) -> float:
    """Return the cutoff of the sealed run: best of 80 percentiles from 50 to 99.9."""
    grid = [float(np.percentile(scores, p)) for p in np.linspace(50, 99.9, 80)]
    return max(grid, key=lambda t: f1_at(scores, y, t))


def compute() -> dict:
    """Return validation and test F1 per model and search, and the gaps that follow."""
    z = np.load(ROOT / "output" / "scores_test.npz")
    y_va, y_te = z["y_va"].astype(int), z["y_te"].astype(int)
    models: dict = {}
    for name, (va, te) in MODELS.items():
        searches = {"every_validation_score": best_cutoff(z[va], y_va)}
        if name in ("autoencoder", "isolation_forest"):
            searches["percentile_grid"] = percentile_cutoff(z[va], y_va)
        models[name] = {
            key: {
                "threshold": t,
                "validation_f1": f1_at(z[va], y_va, t),
                "test_f1": f1_at(z[te], y_te, t),
            }
            for key, t in searches.items()
        }
    full = {m: v["every_validation_score"]["test_f1"] for m, v in models.items()}
    grid = {
        m: v.get("percentile_grid", v["every_validation_score"])["test_f1"]
        for m, v in models.items()
    }
    default = f1_at(z["p_te_mlp"], y_te, 0.5)
    return {
        "models": models,
        "mlp_test_f1_at_0.5": default,
        "mlp_threshold_gain": full["mlp"] - default,
        "gap_mlp_minus_lr": full["mlp"] - full["lr"],
        "gap_best_minus_worst_family": {
            "percentile_grid": max(grid.values()) - min(grid.values()),
            "every_validation_score": max(full.values()) - min(full.values()),
        },
    }


def main() -> None:
    """Write the JSON output and print the gaps."""
    result = compute()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    for key in ("mlp_threshold_gain", "gap_mlp_minus_lr", "gap_best_minus_worst_family"):
        print(key, result[key])


if __name__ == "__main__":
    main()
