<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img src="assets/brand/banner-en-light.svg" width="100%" alt="When the threshold matters more than the model: class reweighting and operating-point dominance in card fraud detection">
</picture>

<h3>With class reweighting, moving the MLP threshold from 0.5 to its validation optimum changes test F1 by 0.545; switching from the MLP to LR changes it by 0.007. Across the four model families, each at its best validation cutoff, the best and the worst differ by 0.574, more than the threshold gain. One dataset, one split.</h3>

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21708708.svg)](https://doi.org/10.5281/zenodo.21708708)
[![Code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](pyproject.toml)
[![Tests](https://img.shields.io/badge/tests-872-informational.svg)](tests/)
[![Seals](https://img.shields.io/badge/reproducible-SHA--256%20seals-informational.svg)](REPRODUCIBILITY.md)
[![CI](https://github.com/ulissesflores/operating-point-dominance/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/operating-point-dominance/actions/workflows/ci.yml)
[![REUSE status](https://api.reuse.software/badge/github.com/ulissesflores/operating-point-dominance)](https://api.reuse.software/info/github.com/ulissesflores/operating-point-dominance)
[![OpenSSF Scorecard](https://api.securityscorecards.dev/projects/github.com/ulissesflores/operating-point-dominance/badge)](https://securityscorecards.dev/viewer/?uri=github.com/ulissesflores/operating-point-dominance)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/operating-point-dominance/blob/main/colab/replication.ipynb)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18540/badge)](https://www.bestpractices.dev/projects/18540)

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

</div>

> [!IMPORTANT]
> **Finding.** On one card-fraud benchmark (ULB/Worldline), with class reweighting, moving the MLP threshold from 0.5 to
> the validation optimum raises test F1 from **0.267 to 0.812**. The optimized MLP and LR differ by **−0.007** in F1, with
> a 95% interval that includes zero. The two effects are not commensurable: the threshold corrects a misconfiguration,
> the architecture compares optimized alternatives. In AUC-PR, the primary metric, LR scores higher, also with an interval
> that includes zero. In an additional analysis outside the sealed protocol, without reweighting, the picture reverses:
> the threshold barely matters and the MLP beats LR in F1. The intervals are in the results below.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/findings-en-dark.svg">
  <img src="assets/brand/findings-en-light.svg" width="100%" alt="Three findings. With class reweighting, the MLP decision threshold moves test F1 from 0.267 at 0.5 to 0.812 at the validation optimum. The MLP-minus-LR gap is -0.007 in F1 (95% interval -0.055 to +0.042), and in AUC-PR the LR is ahead in all 20 seeds and in 95.6% of bootstrap replicates. Without reweighting, an additional analysis outside the sealed protocol, the threshold barely matters (F1 0.855 at 0.5, 0.847 at the optimum) and the MLP beats the LR by +0.097 in F1 (95% interval +0.043 to +0.156).">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" width="100%" alt="Terminal recording: the 37 files of the sealed run and the 2 files of the no-reweighting arm pass their SHA-256 checks, then verify_paper_numbers.py checks 574 mapped occurrences of paper numbers against their outputs">
</picture>

## Paper

**When the threshold matters more than the model: class reweighting and operating-point dominance in card fraud detection** (Codex Hash Research Laboratory, version 1.2.1).

| Edition | PDF | DOCX |
|---|---|---|
| **English** | [**paper-final-en.pdf**](docs/paper/paper-final-en.pdf) | [docx](docs/paper/paper-final-en.docx) |
| Português (Brasil) | [paper-final.pdf](docs/paper/paper-final.pdf) | [docx](docs/paper/paper-final.docx) |
| Español | [paper-final-es.pdf](docs/paper/paper-final-es.pdf) | [docx](docs/paper/paper-final-es.docx) |
| Italiano | [paper-final-it.pdf](docs/paper/paper-final-it.pdf) | [docx](docs/paper/paper-final-it.docx) |

The title compares the threshold with the switch between MLP and LR. It does not hold across all four families.

Same data, same numbers in every edition; the Hebrew README points to the English edition.

## What this contributes

1. **A conditional decomposition of effects.** With a paired bootstrap (10,000 replicates) and a
   20-seed training-variance study, it separates what the operating point and what the model family
   contribute to operational performance, and shows that the answer depends on cost reweighting:
   reweighting couples threshold and architecture. With reweighting, the threshold moves F1 more than
   the switch between MLP and LR, and LR leads in AUC-PR; without it, the threshold barely matters and the MLP leads.
2. **Protocol forensics.** An apparent, statistically significant MLP win (ΔF1 = +0.053, 95% CI
   [+0.019, +0.093]) is shown to be an **artifact of a threshold grid truncated at 0.99** inherited from
   the precedent material; and that material's prevalence-robustness test is refuted (a resampling
   defect locked effective prevalence at about 0.2%).
3. **A leakage-free, auditable protocol.** Scaler fitted on the training split only, cost
   reweighting (no synthetic oversampling), threshold selected on validation only, SHA-256-anchored
   data, scientific results repeated in a second full run, and **tests that compare 574 registered occurrences
   of 157 paper values**, in the English and Portuguese editions, with their outputs;
   configuration constants, figures quoted from the literature and values of the archival notebook
   are listed in `paper_numbers.json` as not covered.

## At a glance

| Item | Value |
|---|---|
| Dataset | ULB/Worldline `creditcard.csv` (284,807 transactions; 0.173% fraud; SHA-256 `76274b69…a89`), not redistributed |
| Split | Stratified 70/15/15, seed 42 (199,364 / 42,721 / 42,722); 74 frauds in the test split |
| Models | MLP 30-64-32-1 (BatchNorm, Dropout 0.2, `pos_weight` ≈ 578.5) · balanced LR · Autoencoder · Isolation Forest |
| Threshold selection | Validation only; two regimes reported (censored grid of the precedent study + uncensored PR curve); percentile grid for Autoencoder and Isolation Forest |
| Inference | Paired bootstrap 10,000×; 20-seed retraining; closed-form precision under prior shift |
| Additional arm (1.2.0) | Same protocol without `pos_weight`/`class_weight`; post hoc, sealed separately (`output/v120/`) |
| Determinism | Single-threaded, deterministic algorithms; two full runs with identical scientific results |

## Quick start

Verify the published results without re-running anything (about one minute):

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run_all.py --seals-only     # both SHA-256 seals
python verify_paper_numbers.py     # 574 mapped occurrences, against their outputs
pytest tests/ -q                   # 872 tests; 9 skipped without the dataset (scripts/get_data.py)
```

Expected output:

```text
[seal] sealed run 20260704T204343Z: 37/37 OK (runs/20260704T204343Z/checksums.sha256)
[seal] v1.2.0 no-weight arm (section 6.7): 2/2 OK (output/v120/SHA256SUMS)
[hashes] 11 files; [numbers] 157 entries, 574 printed values
[OK] every mapped number matches its output
```

Zero-setup alternative: the [Colab notebook](https://colab.research.google.com/github/ulissesflores/operating-point-dominance/blob/main/colab/replication.ipynb)
clones this repository, runs the same checks and the test suite.

### Full replication

`python run_all.py --with-multiseed --with-noweight` downloads and verifies the data, re-runs the experiment, the figures and the run
manifest. Step by step:

1. `python scripts/get_data.py` — downloads `creditcard.csv` and **verifies its SHA-256**; aborts on
   mismatch. Of the two mirrors in this sealed script, the Google Cloud Storage one answered `200` and
   `datahub.io` answered `404` when probed on 2026-07-29; the script tries them in order, so replication
   is unaffected, and the dead entry stays because editing a sealed script would break the seal.
2. `python scripts/run_experiment.py` — full protocol (4 models, 2 threshold regimes, paired
   bootstrap, closed-form prior shift) -> `output/results.json`.
3. `python scripts/verify_original_priorshift_bug.py` — forensic replay of both stress-test variants
   (defective vs. corrected) on the saved scores.
4. `python scripts/multiseed_mlp.py --n-seeds 20` — MLP training variance (about 25 min CPU) ->
   `output/multiseed_mlp.json`.
5. `python scripts/v120/noweight_arm.py` — the additional arm without reweighting ->
   `output/v120/noweight_arm.json`.
6. `python scripts/make_figures.py && (cd scripts && python make_run.py)` — vector figures and the run
   contract (`runs/<id>/manifest.json` + `checksums.sha256`).

On the documented platform, a second full run repeated the scientific results bit for bit; timings, environment records
and vector-figure bytes can differ. What the seals prove, the
honest scope of the determinism claim and what cannot be re-run: [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Results

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/results-en-dark.svg">
  <img src="assets/brand/results-en-light.svg" width="100%" alt="Test F1 by model and threshold. With class reweighting: MLP at 0.5, 0.267; MLP at the validation optimum, 0.812; LR at the optimum, 0.818; Autoencoder, 0.531; Isolation Forest, 0.179. Without reweighting, additional analysis outside the sealed protocol: MLP at 0.5, 0.855; MLP at the optimum, 0.847; LR at the optimum, 0.750.">
</picture>

**With class reweighting (sealed run, seed 42, test split)**

| Model, threshold | Precision | Recall | F1 | AUC-PR |
|---|---|---|---|---|
| MLP, 0.5 (default) | 0.157 | 0.878 | 0.267 | 0.745 |
| MLP, τ\* = 0.9994 | 0.875 | 0.757 | **0.812** | 0.745 |
| LR, τ\* ≈ 0.9999999976 | 0.931 | 0.730 | **0.818** | 0.792 |
| Autoencoder, best validation F1 on the percentile grid | 0.769 | 0.405 | 0.531 | |
| Isolation Forest, best validation F1 on the percentile grid | 0.111 | 0.459 | 0.179 | |

The last two rows take the best of 80 validation percentiles. With every validation score searched, post hoc, their test F1
is 0.571 and 0.244 ([`output/supplement/family_thresholds.json`](output/supplement/family_thresholds.json)).

ΔF1 (MLP − LR) = −0.007 [−0.055, +0.042]: indistinguishable from zero. ΔAUC-PR = −0.047
[−0.111, +0.005]: LR ahead in 95.6% of replicates and in all 20 seeds. MLP across 20 seeds:
F1 0.815 ± 0.016, so the deterministic LR falls inside the MLP's own training variation.

**Without class reweighting (additional analysis, post hoc, sealed in `output/v120/`)**

| Model, threshold | F1 | AUC-PR |
|---|---|---|
| MLP, 0.5 | 0.855 | 0.841 |
| MLP, validation optimum | 0.847 | 0.841 |
| LR, 0.5 | 0.772 | 0.752 |
| LR, validation optimum | 0.750 | 0.752 |

ΔF1 (MLP − LR) = +0.097 [+0.043, +0.156], MLP ahead in all 20 seeds. Full numbers:
[`output/results.json`](output/results.json), [`output/multiseed_mlp.json`](output/multiseed_mlp.json),
[`output/v120/noweight_arm.json`](output/v120/noweight_arm.json); figures in
[`output/figures-en/`](output/figures-en/).

## What is and isn't claimed

**Claimed.** On this benchmark, under this protocol: with class reweighting, the operating point
moves the MLP's F1 far more than the switch between the optimized MLP and LR, and LR leads the MLP in AUC-PR; without reweighting, the
threshold barely matters and the MLP leads, so the conclusion is conditional on reweighting; the
apparent MLP win under the censored grid is a protocol artifact with a mechanical explanation; the
precedent material's prevalence-robustness test is refuted by a resampling defect; the pipeline is
deterministic on the documented platform, where a second full run repeated the scientific results.

**Not claimed.** That the threshold outweighs every change of model family: the best and the worst of the four are
0.639 apart in F1, more than the threshold gain of 0.545, and still 0.574 apart with the full search. Nothing about "fraud detection in general". One dataset, two days of 2013,
PCA-anonymised, **74 frauds in the test split**: the intervals are wide, and absence of evidence of an
F1 difference is **not** evidence of equivalence (a real gap of up to about ±0.05 in F1 is compatible
with these data). The threshold-to-architecture ratio is not a commensurable effect size. The
no-reweighting arm is post hoc. No temporal split, so nothing here speaks to deployment under drift.
Cross-platform numerical identity is **not** claimed.

**Frozen.** The dataset is external and pinned by SHA-256. The seven scripts, the configuration and the
outputs of the published run are sealed by `runs/20260704T204343Z/checksums.sha256`; version 1.2.0
never edits them (see [ADR 0002](docs/adr/0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)).
Declared debt in sealed files is listed in [`docs/code-reference.md`](docs/code-reference.md).

## Integrity

```bash
shasum -a 256 -c runs/20260704T204343Z/checksums.sha256   # 37 files: 7 scripts, config, manifest, 28 outputs
shasum -a 256 -c output/v120/SHA256SUMS                     # 2 files: the no-reweighting arm and its output
python verify_paper_numbers.py                              # 157 values, 574 printed occurrences
```

On Linux, `sha256sum -c` does the same. CI runs these checks, the tests and `reuse lint` on pushes to `main` and on pull requests,
in a clean checkout, as blocking jobs; architecture decisions are recorded in [`docs/adr/`](docs/adr/).

## Layout

```text
README*.md              this file in 5 languages
docs/paper/             the paper in PDF and DOCX, one file per edition
docs/adr/               architecture decision records
docs/code-reference.md  file-by-file reference, including the sealed files
docs/findings.md        findings and sensitivity of version 1.2.0
docs/source/            archival notebook of the precedent study (execution-account metadata removed)
configs/run.json        main experiment settings and protocol parameters
scripts/                experiment, multi-seed, forensics, figures, run manifest, hashing
scripts/v120/           the additional no-reweighting arm
scripts/supplement/     post hoc comparison of the threshold gain with the gaps between families
output/                 results.json, raw scores, CSV tables, figures (PDF, SVG, PNG)
output/v120/            no-reweighting output + its SHA256SUMS
output/supplement/      its output, outside the seals
runs/<id>/              manifest.json + checksums.sha256 of the sealed run
paper_numbers.json      each paper number with an output key -> script -> output -> key
verify_paper_numbers.py checks paper_numbers.json against the outputs
tests/                  data, split and scaler reference checks, results, export, metadata, printed numbers, artwork numbers
colab/                  zero-setup replication notebook
assets/                 banner, finding cards, results chart, terminal recording
schema/                 run-manifest schema
LICENSES/               full licence texts
Dockerfile              image that runs the test suite (python:3.11-slim pinned by digest)
SECURITY.md             how to report a vulnerability
CONTRIBUTING.md         how to propose a change without touching the sealed files
```

## Author

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores** — CTO and chief researcher, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com) ·
[Page of this repository](https://ulissesflores.com/en/repositorios/operating-point-dominance)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](https://lattes.cnpq.br/6905246706890561)

## Citation

Cite the concept DOI [`10.5281/zenodo.21708708`](https://doi.org/10.5281/zenodo.21708708): it covers
all versions and always resolves to the latest release. Each release also has its own version DOI,
listed on the Zenodo record.

```bibtex
@misc{flores2026threshold,
  author    = {Flores, Carlos Ulisses},
  title     = {When the threshold matters more than the model: class reweighting and
               operating-point dominance in card fraud detection},
  year      = {2026},
  publisher = {Zenodo},
  note      = {Codex Hash Research Laboratory},
  doi       = {10.5281/zenodo.21708708},
  url       = {https://github.com/ulissesflores/operating-point-dominance},
}
```

Machine-readable metadata: [`CITATION.cff`](CITATION.cff) · [`codemeta.json`](codemeta.json) ·
[`.zenodo.json`](.zenodo.json).

## License

- **Code** (`scripts/`, `tests/`, `run_all.py`, `verify_paper_numbers.py`, `assets/brand/make_brand.py`): [Apache-2.0](LICENSE)
- **Content** (paper, figures, documentation, artwork): [CC BY 4.0](LICENSES/CC-BY-4.0.txt)
- **Laboratory mark** (`assets/brand/lab-lockup-*.png`): not licensed for reuse; see [`NOTICE`](NOTICE)

Per-file licensing follows [REUSE](https://reuse.software/) ([`REUSE.toml`](REUSE.toml)).

## Anchor references

Exact entries from the paper's reference list (APA 7).

- Abdelhamid, M., & Desai, A. (2024). *Balancing the scales: A comprehensive study on tackling class imbalance in binary classification*. arXiv. https://doi.org/10.48550/arXiv.2409.19751
- Bouthillier, X., Delaunay, P., Bronzi, M., Trofimov, A., Nichyporuk, B., Szeto, J., Mohammadi Sepahvand, N., Raff, E., Madan, K., Voleti, V., Ebrahimi Kahou, S., Michalski, V., Serdyuk, D., Arbel, T., Pal, C., Varoquaux, G., & Vincent, P. (2021). Accounting for variance in machine learning benchmarks. *Proceedings of Machine Learning and Systems, 3*. https://doi.org/10.48550/arXiv.2103.03098
- Hand, D. J. (2006). Classifier technology and the illusion of progress. *Statistical Science, 21*(1), 1–14. https://doi.org/10.1214/088342306000000060
- Hayat, K., & Magnier, B. (2025). Data leakage and deceptive performance: A critical examination of credit card fraud detection methodologies. *Mathematics, 13*(16), Article 2563. https://doi.org/10.3390/math13162563
- van den Goorbergh, R., van Smeden, M., Timmerman, D., & Van Calster, B. (2022). The harm of class imbalance corrections for risk prediction models: Illustration and simulation using logistic regression. *Journal of the American Medical Informatics Association, 29*(9), 1525–1534. https://doi.org/10.1093/jamia/ocac093

**Correction.** The README of version 1.2.1 said the threshold moves F1 "far more than the choice of model". That holds for MLP against LR; across the four families, the gap exceeds the threshold gain. It also called the percentile cutoffs "F1-optimal" and printed a precision of 0.112 instead of 0.111. The sealed results do not change.
