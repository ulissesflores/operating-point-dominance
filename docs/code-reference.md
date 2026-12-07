<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Code reference: the sealed files

Seven scripts and one configuration file are sealed by
`runs/20260704T204343Z/checksums.sha256`. Editing any of them without a fresh run would break the
data-to-results chain the paper relies on, so they carry no SPDX header and no standard module
docstring. This page documents them file by file instead: purpose, inputs, outputs, author and
licence. Files that were not sealed (`run_all.py`, `tests/`, `scripts/make_figures_en.py`,
`scripts/make_figures_i18n.py`, `scripts/v120/noweight_arm.py`, `verify_paper_numbers.py`, the CI
workflow) carry the header and docstring themselves, and `REUSE.toml` covers the sealed ones.

**Author of every file below:** Carlos Ulisses Flores (Codex Hash Ltda.), ORCID
[0000-0002-6034-7765](https://orcid.org/0000-0002-6034-7765).
**Licence:** Apache-2.0 (code and configuration). Repository:
<https://github.com/ulissesflores/operating-point-dominance>.

## Pipeline order

`get_data.py` -> `run_experiment.py` -> `verify_original_priorshift_bug.py` ->
`multiseed_mlp.py` (optional, about 25 min of CPU) -> `make_figures.py` -> `make_run.py`.
`hash_utils.py` is a helper imported by `make_run.py`. `python run_all.py` runs the sequence.

## Scripts

| File | Purpose | Inputs | Outputs |
|---|---|---|---|
| `scripts/get_data.py` | Download `creditcard.csv` from a public mirror and abort unless its SHA-256 equals the hash recorded in `configs/run.json`. | `configs/run.json`; network access to a mirror | `data/creditcard.csv` (not redistributed, not committed) |
| `scripts/run_experiment.py` | The experiment: stratified 70/15/15 split, train-only scaler, MLP, Logistic Regression, Autoencoder and Isolation Forest, threshold selection on validation (censored grid and uncensored optimum), paired bootstrap of MLP versus LR, closed-form prior shift with Monte Carlo check, permutation importance. | `configs/run.json`, `data/creditcard.csv` | `output/results.json`, `output/scores_test.npz`, `output/tables/table1..4_*.csv` |
| `scripts/verify_original_priorshift_bug.py` | Forensic replay of the prior-shift stress test of the 2025 precedent report, in its defective form (positives capped at the observed count) and corrected, over the saved test scores. | `output/results.json`, `output/scores_test.npz` | `output/priorshift_bug_verification.json` |
| `scripts/multiseed_mlp.py` | Training-variance study: retrain the MLP under 20 seeds on the same split and scaler, select the threshold on validation per seed, record test F1 and AUC-PR. Run with `--n-seeds 20`. | `configs/run.json`, `data/creditcard.csv`, `output/results.json` | `output/multiseed_mlp.json` |
| `scripts/make_figures.py` | Render the seven figures of the paper (PDF, PNG and SVG each) from the saved results; each figure maps to one claim. Labels are in Portuguese; the English edition uses `scripts/make_figures_en.py`, which imports this module, and the Spanish and Italian editions use `scripts/make_figures_i18n.py`, which reuses that wrapper. | `output/results.json`, `output/scores_test.npz` | `output/figures/fig1..fig7_*.{pdf,png,svg}` (21 files) |
| `scripts/make_run.py` | Assemble the run record: manifest (environment, parameters, dataset hash, artifact list) and the SHA-256 checksums that seal the run. Run with `--note "<text>"`. | all sealed scripts, config, outputs and figures | `runs/<timestamp>/{manifest.json, checksums.sha256, checksums-data.sha256}` |
| `scripts/hash_utils.py` | Streaming SHA-256, checksum-file writer, `pip freeze` capture and environment fingerprint, used by `make_run.py`. | files to hash | return values; the checksum file when asked |

## Configuration

| File | Purpose | Contents |
|---|---|---|
| `configs/run.json` | Every hyperparameter and protocol contract of the sealed run, read by the scripts above. | dataset path, expected SHA-256 and shape; seed 42; split fractions; MLP and Autoencoder architecture, epochs, batch size and learning rate; Logistic Regression and Isolation Forest settings; threshold grids; prior-shift ratios; permutation repeats; bootstrap replicates and level; determinism settings |

The archival notebook (`docs/source/estudo_caso_fraude_cartao_pytorch_v3p2_final_full.ipynb`) carries no SPDX header: its SHA-256 is printed in the paper, so adding one would change the printed hash. Its licence (Apache-2.0) is assigned by `REUSE.toml` ([ADR 0004](adr/0004-archival-notebook-without-execution-account-metadata-and-without-spdx-header.md)).

The post hoc arm of paper section 6.7 (`scripts/v120/noweight_arm.py`) is not sealed by the old run:
it has its own seal, `output/v120/SHA256SUMS`. `python run_all.py --seals-only` verifies both seals.

## Declared debt

These items sit inside sealed files and are not patched out of band. They are paid in a re-run with
a new seal, never by editing the sealed files.

| Item | Where | Measured |
|---|---|---|
| Lint findings | the seven sealed scripts | 25 `ruff` findings with the target rule set in `pyproject.toml` (7 D205, 7 D103, 4 E501, 3 I001, 2 UP017, 1 D209, 1 D401), measured on 2026-11-30 with ruff 0.17.6; the CI job that reports them is informational |
| Docstring coverage | the seven sealed scripts | 63.8% (30 of 47 definitions documented; 17 missing, 11 of them in `run_experiment.py`), measured on 2026-11-30 with interrogate 1.7.0, against the target of 100% |
| Authoring repository in the run record | `scripts/make_run.py` line 58 and `runs/20260704T204343Z/manifest.json` line 5 | the field `git.repository_url` names the repository where the run was executed, not this public repository |
| Dead mirror | `scripts/get_data.py` line 22 | the `datahub.io` mirror no longer answers; the first mirror is tried first, so the download is unaffected |
| Internal phase labels in docstrings | `scripts/multiseed_mlp.py` line 1, `scripts/run_experiment.py` lines 8, 206, 282 and 332 | docstrings carry labels of the authoring workflow and point to a working note that is not part of this repository; the protocol they describe is documented in `REPRODUCIBILITY.md` and in the paper |
| Free-text note in the run record | `runs/20260704T204343Z/manifest.json`, field `notes` | a short status note written when the run was sealed; it carries no parameter or result |
| Portuguese run message | `scripts/get_data.py` line 37 | one console message is in Portuguese |
