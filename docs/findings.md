<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Findings and sensitivity (version 1.2.0)

This page restates the results of the paper in short form. Every number below is a number printed in the paper and
listed in [`paper_numbers.json`](../paper_numbers.json), which maps it to the script, output file and key that
produce it; [`tests/test_paper_numbers.py`](../tests/test_paper_numbers.py) and
[`tests/test_brand.py`](../tests/test_brand.py) assert them. Where the numbers are computed:
[`output/results.json`](../output/results.json) (sealed run, seed 42),
[`output/multiseed_mlp.json`](../output/multiseed_mlp.json) (20 seeds) and
[`output/v120/noweight_arm.json`](../output/v120/noweight_arm.json) (additional analysis). The reasoning, the
limitations and the full tables are in the paper (`docs/paper/`); the decisions behind how this package treats the
sealed run and the additional analysis are in [`docs/adr/`](adr/).

## Finding

On the ULB/Worldline benchmark (284,807 transactions, 0.173% fraud), with class reweighting, moving the MLP
threshold from 0.5 to the validation optimum raises test F1 from **0.267 to 0.812 (+0.545)**, while the
MLP-minus-LR gap in F1 is **−0.007** (paired 95% CI [−0.055, +0.042]). The two effects are **not
commensurable**: the threshold corrects a misconfiguration, the architecture compares optimized alternatives
(the ratio is about 10 against the edge of the interval, about 80 against the point). In AUC-PR, the primary
metric, **LR is ahead of the MLP in all 20 seeds and in 95.6% of replicates**. An additional analysis outside the
sealed protocol, **without reweighting, reverses the picture**: the MLP threshold barely matters (F1 0.855 at 0.5,
0.847 at the optimum) and the MLP beats LR (ΔF1 = +0.097 [+0.043, +0.156]).

**Supplement, outside the paper and `paper_numbers.json`.** "Architecture" here means MLP against LR. Across the four families the threshold gain is not the larger effect: LR and
Isolation Forest, the best and the worst, are 0.639 apart in test F1 in the published table. That table picks the
Autoencoder and Isolation Forest cutoffs from 80 validation percentiles. With every validation score searched, post hoc,
their test F1 scores are 0.571 and 0.244 instead of 0.531 and 0.179, and the gap is 0.574
(`scripts/supplement/family_thresholds.py`).

## Results

With class reweighting (sealed run, seed 42, test split of 42,722 transactions with 74 frauds):

| Quantity | Value |
|---|---|
| MLP test F1 at 0.5 | 0.267 |
| MLP test F1 at the validation optimum | 0.812 |
| Threshold effect on the MLP F1 | +0.545 |
| LR test F1 at the validation optimum | 0.818 |
| Autoencoder test F1 (best F1 threshold) | 0.531 |
| Isolation Forest test F1 (best F1 threshold) | 0.179 |
| ΔF1, MLP − LR (paired bootstrap, 10,000 replicates) | −0.007 [−0.055, +0.042] |
| MLP test AUC-PR | 0.745 |
| LR test AUC-PR | 0.792 |
| ΔAUC-PR, MLP − LR | −0.047 [−0.111, +0.005] |
| Replicates in which LR is ahead in AUC-PR | 95.6% |
| Seeds in which LR is ahead in AUC-PR | 20 of 20 |
| MLP test F1 over 20 seeds, mean and standard deviation | 0.815 ± 0.016 |
| Seeds in which the MLP is ahead of LR in F1 | 8 of 20 |

## Sensitivity

**Without class reweighting** (additional analysis, post hoc, sealed separately in `output/v120/`; same partition,
scaler, architectures, threshold rule, bootstrap and seeds, one change: no `pos_weight`/`class_weight`):

| Quantity | Value |
|---|---|
| MLP test F1 at 0.5 | 0.855 |
| MLP test F1 at the validation optimum | 0.847 |
| LR test F1 at the validation optimum | 0.750 |
| MLP test AUC-PR | 0.841 |
| LR test AUC-PR | 0.752 |
| ΔF1, MLP − LR | +0.097 [+0.043, +0.156] |
| Seeds in which the MLP is ahead of LR in F1 | 20 of 20 |

The conclusion is therefore conditional: cost reweighting couples threshold and architecture. With it, the
threshold dominates F1 and LR leads in AUC-PR; without it, the threshold barely matters and the MLP leads.

**Threshold grid.** An apparent, statistically significant MLP win (ΔF1 = +0.053) appears when the threshold grid
is truncated at 0.99; it is an artifact of that truncation and disappears when the grid is not censored (paper,
section 6.2).

## What is and isn't claimed

**Claimed.** On this benchmark, under this protocol: with class reweighting, the operating point moves F1 far more
than the model family, and LR leads the MLP in AUC-PR; without reweighting, the threshold barely matters and the
MLP leads.

**Not claimed.** Nothing about fraud detection in general: one dataset, two days of 2013, PCA-anonymised, 74 frauds
in the test split, so the intervals are wide and the absence of evidence of an F1 difference is not evidence of
equivalence. The threshold-to-architecture ratio is not a commensurable effect size. The no-reweighting analysis
is post hoc. There is no temporal split, so nothing here speaks to deployment under drift.
