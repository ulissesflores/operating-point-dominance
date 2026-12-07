# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Train the MLP and logistic regression without cost reweighting (paper section 6.7).

Purpose
-------
Test whether the main finding survives when the cost reweighting is removed. The arm
reuses everything of the sealed run (same stratified 70/15/15 partition with seed 42,
same train-only scaler, same architectures, epochs and optimizer, same
threshold-selection rule -- the uncensored validation-F1 optimum --, same paired
bootstrap with 10,000 replicates and seed 42, same 20 training seeds). The only change
is the removal of ``pos_weight`` (MLP, set to 1.0) and ``class_weight`` (logistic
regression, set to ``None``).

A control re-trains the weighted MLP through the local copy of ``train_mlp`` and must
reproduce the MLP test F1 at the uncensored threshold stored in ``output/results.json``;
the absolute difference is written to the output as ``control_weighted_mlp.abs_diff``.

Inputs
------
``configs/run.json``, ``data/creditcard.csv`` (not redistributed; fetch it with
``scripts/get_data.py``), ``output/results.json`` and the sealed module
``scripts/run_experiment.py`` (imported read-only).

Outputs
-------
``output/v120/noweight_arm.json`` (the only file written). The seal of this arm is
``output/v120/SHA256SUMS``.

How to run
----------
From the repository root, with the pinned environment (``requirements.lock``)::

    python scripts/v120/noweight_arm.py

or through ``python run_all.py --with-noweight``. Cost: about 10 minutes of CPU.

Status
------
Post hoc, outside the sealed 2026-07-04 protocol, paper section 6.7. It is not
pre-registered and is not covered by ``runs/20260704T204343Z/checksums.sha256``.

Author
------
Carlos Ulisses Flores (Codex Hash Ltda.), ORCID 0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/operating-point-dominance
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import run_experiment as rx  # noqa: E402  (sealed pipeline: reused read-only)

OUT = ROOT / "output" / "v120"


def train_mlp_pw(Xtr, ytr, Xva, yva, cfg, pos_weight_value):
    """Train an MLP exactly as ``run_experiment.train_mlp`` but with a chosen ``pos_weight``.

    Parameters
    ----------
    Xtr, ytr : numpy.ndarray
        Scaled training features and labels.
    Xva, yva : numpy.ndarray
        Scaled validation features and labels (model selection by F1 at 0.5).
    cfg : dict
        The ``mlp`` block of ``configs/run.json``.
    pos_weight_value : float
        Positive-class weight of the BCE loss (1.0 means no reweighting).

    Returns
    -------
    callable
        ``predict(X)`` returning positive-class probabilities as a 1-D array.
    """
    import torch
    from sklearn.metrics import f1_score
    from torch import nn
    from torch.utils.data import DataLoader, TensorDataset

    model = rx.build_mlp(Xtr.shape[1], tuple(cfg["hidden"]), cfg["p_drop"])
    crit = nn.BCEWithLogitsLoss(pos_weight=torch.tensor([pos_weight_value], dtype=torch.float32))
    opt = torch.optim.Adam(model.parameters(), lr=cfg["lr"])
    Xtr_t = torch.tensor(Xtr, dtype=torch.float32)
    ytr_t = torch.tensor(ytr, dtype=torch.float32).unsqueeze(1)
    Xva_t = torch.tensor(Xva, dtype=torch.float32)
    yva_t = torch.tensor(yva, dtype=torch.float32).unsqueeze(1)

    def pass_epoch(X_t, y_t, train):
        """Run one pass over ``(X_t, y_t)``; update the weights only when ``train`` is true."""
        dl = DataLoader(TensorDataset(X_t, y_t), batch_size=cfg["batch_size"], shuffle=train)
        probs, gts = [], []
        model.train() if train else model.eval()
        for xb, yb in dl:
            with torch.set_grad_enabled(train):
                logits = model(xb)
                loss = crit(logits, yb)
                if train:
                    opt.zero_grad()
                    loss.backward()
                    opt.step()
            probs.append(torch.sigmoid(logits).detach().numpy())
            gts.append(yb.numpy())
        return np.vstack(gts).ravel().astype(int), np.vstack(probs).ravel()

    best, state = -1.0, None
    for _ in range(cfg["epochs"]):
        pass_epoch(Xtr_t, ytr_t, True)
        yv, pv = pass_epoch(Xva_t, yva_t, False)
        f1 = f1_score(yv, (pv >= 0.5).astype(int), zero_division=0)
        if f1 > best:
            best, state = f1, {k: v.clone() for k, v in model.state_dict().items()}
    model.load_state_dict(state)
    model.eval()

    def predict(X):
        """Return positive-class probabilities for the scaled features ``X``."""
        with torch.no_grad():
            return torch.sigmoid(model(torch.tensor(X, dtype=torch.float32))).numpy().ravel()

    return predict


def main() -> None:
    """Run the control, the two no-weight models, the bootstrap and the 20 seeds, then save."""
    import platform

    import numpy
    import pandas
    import sklearn
    import torch
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import average_precision_score, f1_score, roc_auc_score
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler

    t0 = time.time()
    cfg = rx.load_config(ROOT / "configs" / "run.json")
    digest = rx.sha256_file(ROOT / cfg["dataset"]["path"])
    assert digest == cfg["dataset"]["sha256_expected"], "dataset hash mismatch"

    rx.set_all_seeds(cfg["seed"])
    df = pd.read_csv(ROOT / cfg["dataset"]["path"])
    y = df["Class"].astype(int).values
    X = df.drop(columns=["Class"])
    X_tr, X_tmp, y_tr, y_tmp = train_test_split(
        X, y, test_size=cfg["split"]["test_size_tmp"], random_state=cfg["seed"], stratify=y
    )
    X_va, X_te, y_va, y_te = train_test_split(
        X_tmp,
        y_tmp,
        test_size=cfg["split"]["val_test_ratio"],
        random_state=cfg["seed"],
        stratify=y_tmp,
    )
    sc = StandardScaler()
    X_tr_s, X_va_s, X_te_s = sc.fit_transform(X_tr), sc.transform(X_va), sc.transform(X_te)
    pos_w = float((y_tr == 0).sum() / (y_tr == 1).sum())

    def f1_at(yt, p, t):
        """Return the F1 of probabilities ``p`` against labels ``yt`` at threshold ``t``."""
        return float(f1_score(yt, (p >= t).astype(int), zero_division=0))

    def summarize(p_va, p_te):
        """Return threshold, F1 (0.5 and t*) and AUCs from validation/test probabilities."""
        t, _ = rx.uncensored_f1_threshold(y_va, p_va)
        return {
            "t_uncensored": t,
            "f1_test_at_0.5": f1_at(y_te, p_te, 0.5),
            "f1_test_at_tstar": f1_at(y_te, p_te, t),
            "auc_pr_test": float(average_precision_score(y_te, p_te)),
            "auc_roc_test": float(roc_auc_score(y_te, p_te)),
        }

    out = {
        "protocol": "same partition/scaler/architecture/threshold rule/bootstrap/seeds "
        "as sealed run; only pos_weight (MLP) and class_weight (LR) removed",
        "dataset_sha256": digest,
        "pos_weight_sealed": pos_w,
    }

    # control: weighted MLP through the copy must reproduce results.json
    rx.set_all_seeds(cfg["seed"])
    pred_w = train_mlp_pw(X_tr_s, y_tr, X_va_s, y_va, cfg["mlp"], pos_w)
    ctrl = summarize(pred_w(X_va_s), pred_w(X_te_s))
    sealed = json.loads((ROOT / "output" / "results.json").read_text())
    sealed_f1 = next(m["f1"] for m in sealed["metrics"] if m["model"] == "MLP_test@t*unc")
    out["control_weighted_mlp"] = {
        **ctrl,
        "sealed_f1_test_at_tstar": sealed_f1,
        "abs_diff": abs(ctrl["f1_test_at_tstar"] - sealed_f1),
    }
    print("control", out["control_weighted_mlp"], flush=True)

    # arm: MLP without pos_weight
    rx.set_all_seeds(cfg["seed"])
    pred_u = train_mlp_pw(X_tr_s, y_tr, X_va_s, y_va, cfg["mlp"], 1.0)
    p_va, p_te = pred_u(X_va_s), pred_u(X_te_s)
    out["mlp_noweight"] = summarize(p_va, p_te)

    # arm: LR without class_weight
    lr = LogisticRegression(
        max_iter=cfg["logistic_regression"]["max_iter"],
        class_weight=None,
        solver=cfg["logistic_regression"]["solver"],
    )
    lr.fit(X_tr_s, y_tr)
    l_va, l_te = lr.predict_proba(X_va_s)[:, 1], lr.predict_proba(X_te_s)[:, 1]
    out["lr_noweight"] = summarize(l_va, l_te)

    # paired bootstrap, same function/params/seed as the sealed analysis
    t_m, t_l = out["mlp_noweight"]["t_uncensored"], out["lr_noweight"]["t_uncensored"]
    out["bootstrap_mlp_vs_lr_uncensored"] = rx.paired_bootstrap(
        y_te,
        p_te,
        t_m,
        l_te,
        t_l,
        cfg["bootstrap"]["n_replicates"],
        cfg["bootstrap"]["level"],
        cfg["bootstrap"]["random_state"],
    )

    # effect sizes in this arm
    m, lr_m = out["mlp_noweight"], out["lr_noweight"]
    out["effects"] = {
        "threshold_effect_mlp_f1_tstar_minus_0.5": m["f1_test_at_tstar"] - m["f1_test_at_0.5"],
        "architecture_effect_f1_mlp_minus_lr_at_tstar": m["f1_test_at_tstar"]
        - lr_m["f1_test_at_tstar"],
        "architecture_effect_auc_pr_mlp_minus_lr": m["auc_pr_test"] - lr_m["auc_pr_test"],
    }

    # 20 training seeds (MLP without pos_weight), fixed split/scaler
    rows = []
    for seed in range(1, 21):
        torch.manual_seed(seed)
        np.random.seed(seed)
        pr = train_mlp_pw(X_tr_s, y_tr, X_va_s, y_va, cfg["mlp"], 1.0)
        s = summarize(pr(X_va_s), pr(X_te_s))
        s["seed"] = seed
        rows.append(s)
        print(
            f"[seed {seed:02d}] f1*={s['f1_test_at_tstar']:.4f} f1@.5={s['f1_test_at_0.5']:.4f} "
            f"aucpr={s['auc_pr_test']:.4f}",
            flush=True,
        )
    f1s = np.array([r["f1_test_at_tstar"] for r in rows])
    aps = np.array([r["auc_pr_test"] for r in rows])
    f05 = np.array([r["f1_test_at_0.5"] for r in rows])
    out["multiseed_mlp_noweight"] = {
        "n_seeds": 20,
        "seeds": rows,
        "f1_at_tstar": {
            "mean": float(f1s.mean()),
            "std": float(f1s.std(ddof=1)),
            "min": float(f1s.min()),
            "max": float(f1s.max()),
        },
        "f1_at_0.5": {"mean": float(f05.mean()), "std": float(f05.std(ddof=1))},
        "auc_pr": {
            "mean": float(aps.mean()),
            "std": float(aps.std(ddof=1)),
            "min": float(aps.min()),
            "max": float(aps.max()),
        },
        "lr_f1_at_tstar": lr_m["f1_test_at_tstar"],
        "lr_auc_pr": lr_m["auc_pr_test"],
        "n_seeds_mlp_beats_lr_f1": int((f1s > lr_m["f1_test_at_tstar"]).sum()),
        "n_seeds_lr_beats_mlp_auc_pr": int((aps < lr_m["auc_pr_test"]).sum()),
        "gap_vs_lr_f1_per_seed": [float(v - lr_m["f1_test_at_tstar"]) for v in f1s],
    }

    out["environment"] = {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "torch": torch.__version__,
        "scikit-learn": sklearn.__version__,
        "numpy": numpy.__version__,
        "pandas": pandas.__version__,
    }
    out["runtime_seconds"] = round(time.time() - t0, 1)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "noweight_arm.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(
        "[OK]",
        (OUT / "noweight_arm.json").relative_to(ROOT).as_posix(),
        out["runtime_seconds"],
        "s",
    )


if __name__ == "__main__":
    main()
