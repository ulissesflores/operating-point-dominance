# Reproducibility

The step-by-step commands live in [`README.md`](README.md) (*Quick start* and
*Five-step replication protocol*). This file states what the seals actually
prove, what is reproducible and to what precision, and what cannot be changed
inside this package.

## Two seals, and why they are not the same guarantee

| Stage | What it is | What the seal proves |
|---|---|---|
| **Data** | `creditcard.csv` (284,807 transactions), maintained by ULB/Worldline and **not redistributed here** | **Identity.** `runs/20260704T204343Z/checksums-data.sha256` pins one SHA-256 (`76274b69…551a89`). `scripts/get_data.py` fetches from the public source and aborts on mismatch — so you compute on the same bytes the paper did, without this repository re-hosting third-party data. |
| **Derivation** | Everything computed *from* that file: `output/results.json`, raw scores, tables, figures, and every number in the paper | **Reproducibility.** Given the same data and a compatible environment, the pipeline regenerates the results; on the same platform it does so bit-for-bit (verified across two independent full executions). |

Conflating the two would over-claim. The dataset is **external and pinned**; the
derivation is **reproducible**.

## Track 1 (light): verifying the published artifact without re-running anything

```bash
sha256sum -c runs/20260704T204343Z/checksums.sha256    # macOS: shasum -a 256 -c
```

```bash
python run_all.py --seals-only    # both seals: the run above and output/v120/SHA256SUMS
```

The first seal holds 37 files — the 7 scripts, `configs/run.json`, the run
manifest, and all 28 outputs; the second holds the script of the Section 6.7
arm and its output. Neither seal covers the DOCX or PDF editions of the paper. Any edit to a
sealed file without a fresh run makes this fail loudly.
The same check runs in CI on pushes to `main` and on pull requests (`.github/workflows/ci.yml`), together
with the test suite and a syntax pass.

> **A legitimate re-run also makes this check fail — and that is not tampering.**
> Re-executing the pipeline rewrites the figure files, and PDF/SVG carry a
> creation timestamp (`/CreationDate`, `<dc:date>`) plus randomly generated
> matplotlib element IDs. A full re-run on this machine reported **15 of the 37
> as FAILED**, all of them figure files, with **zero** change in content: the 7
> PNGs stayed bit-identical, `output/results.json` differed in exactly one field
> out of 743 (`runtime_seconds`, wall-clock), and once the timestamp and the
> random IDs are normalised, 20 of the 21 vector files match byte for byte (the
> 21st only in the `id="image…"` attributes of its rasterised insets).
>
> So: run `sha256sum -c` **against the published artifact** to verify what was
> released. After your own re-run, compare *content* instead — `output/results.json`
> field by field (ignoring `runtime_seconds`) and the PNGs by hash. Reading 15
> `FAILED` lines as evidence of a doctored package would be the wrong conclusion.

## Track 2 (full): re-running the pipeline, and the honest scope of determinism

Re-running steps 2–5 of the protocol **on the same platform** is expected to repeat
`output/results.json`. The author's second full run, described above, matched it in every field except
`runtime_seconds`; the outputs of that run are not kept in this repository, so the comparison cannot be checked here. The seed (42), the split and the main settings are in
[`configs/run.json`](configs/run.json).

Bit-for-bit equality is **not** claimed across platforms: PyTorch and BLAS
kernels differ by CPU architecture and library build, which can move the last
decimals. What the paper claims does not depend on those decimals: the threshold
effect (+0.545 in F1) is about 10 times the edge of the 95% paired-bootstrap
interval of the architecture gap (−0.007; interval [−0.055; +0.042], which contains
zero). The sign of the architecture gap is **not** claimed: it changes with the
training seed (the MLP beats the Logistic Regression in 8 of the 20 seeds) and with
the ceiling of the threshold grid (paper, Sections 6.2 and 6.3).

## Environment

| File | Role |
|---|---|
| `requirements.txt` | Direct dependencies, exactly pinned. Enough to reproduce. |
| `requirements.lock` | Full transitive closure of the sealed run, generated verbatim from `environment.pip_freeze` in the run manifest (31 packages). Use it to match the original environment exactly. |

The published results were produced on **Python 3.11.15 (CPython), macOS-26.6
arm64**, recorded in `runs/20260704T204343Z/manifest.json`. CI additionally runs
the suite on Linux under Python 3.11 (the pinned stack targets 3.11 only).

**A newer environment does not reproduce the numbers.** `pip-audit` reports 102 advisories against `torch 2.6.0`,
`pillow 12.3.0` and `filelock 3.29.5` in `requirements.lock` (2026-12-22); 69 of them are rated medium or higher and have
a fixed version. Re-running `scripts/run_experiment.py` on the same Mac in two environments gave: with the locked
environment, all 743 values of `output/results.json` and all ten score arrays of `output/scores_test.npz` are identical
to the sealed run (only `runtime_seconds` differs); with the direct pins unchanged and `torch 2.16.0`, `pillow 13.0.0`,
`filelock 4.7.0`, 394 of the 743 values differ (the neural models, the MLP and the autoencoder; the Logistic Regression
and Isolation Forest scores are identical). So the lock stays as the record of the sealed run and no second file ships.
Details and the code paths that touch the advisories: [ADR 0012](docs/adr/0012-the-pinned-environment-stays-a-newer-one-changes-the-numbers.md).

Cost note: step 4 of the protocol (`multiseed_mlp.py --n-seeds 20`, ~25 min CPU) and the
section 6.7 arm (`scripts/v120/noweight_arm.py`, ~10 min CPU) are opt-in — `run_all.py` skips
them unless asked (`--with-multiseed`, `--with-noweight`).

## The section 6.7 arm: post hoc, outside the sealed run

Paper section 6.7 reports an additional analysis of version 1.2.0 that removes the cost
reweighting (`pos_weight` set to 1 in the MLP, no `class_weight` in the Logistic Regression)
and keeps everything else of the sealed run: same partition, scaler, architectures, threshold
rule, paired bootstrap (10,000 replicates, seed 42) and 20 training seeds. It is **not
pre-registered** and is **not** covered by `runs/20260704T204343Z/checksums.sha256`.

| Item | Where |
|---|---|
| Script | `scripts/v120/noweight_arm.py` (writes only `output/v120/noweight_arm.json`) |
| Output | `output/v120/noweight_arm.json` |
| Seal of the arm | `output/v120/SHA256SUMS` (script and output, paths relative to the repository root) |
| Control | the reweighted MLP, retrained by the same script, reproduces the sealed test F1 at the uncensored threshold (`control_weighted_mlp.abs_diff` = 0.0) |
| Cost | about 10 min of CPU (580 s measured) |
| Environment | Python 3.11.18, torch 2.6.0, scikit-learn 1.6.1, numpy 2.0.2, pandas 2.2.2 (the pinned libraries of `requirements.lock`; the sealed run recorded Python 3.11.15) |

```bash
python run_all.py --seals-only           # verifies the sealed-run seal AND the arm's seal
python run_all.py --with-noweight        # re-runs the pipeline and the arm (needs the dataset)
python scripts/v120/noweight_arm.py      # re-runs only the arm
```

A re-run of the arm rewrites `output/v120/noweight_arm.json`; `runtime_seconds` and
`environment` change, so the hash in `output/v120/SHA256SUMS` will differ while the content
does not. A re-run of the script from a clean copy of this tree on 2026-11-30 reproduced every
other field of the committed file. `python verify_paper_numbers.py` checks each number printed
in the two editions that has an output key against the outputs of both runs (see `paper_numbers.json`).

## Test suite

872 tests are collected. Without `data/creditcard.csv`, 9 of them are
skipped (eight read the dataset, one shares their skip condition) and 863 run; CI downloads the dataset, so nothing is skipped there.

| File | Tests | Covers |
|---|---|---|
| `tests/test_data.py` | 3 | dataset SHA-256 anchor, shape and prevalence, column set |
| `tests/test_protocol.py` | 5 | split sizes and stratification, scaler fit on train only, `pos_weight` = class ratio, no SMOTE anywhere — the leakage classes are excluded by construction, and the tests assert it |
| `tests/test_results.py` | 10 | the thesis itself: threshold swing dominates, uncensored gap is a tie within noise, the censored-grid artifact, bootstrap block complete, closed-form prior shift vs. Monte Carlo, confusion matrices consistent with the reported metrics |
| `tests/test_metadata.py` | 1 | the version agrees across `CITATION.cff`, `.zenodo.json`, `codemeta.json` and `pyproject.toml` — a three-of-four bump would ship an **immutable** Zenodo deposit showing the wrong version |
| `tests/test_export.py` | 11 | published-DOCX contract, checked on **both editions** (PT-BR and EN): page breaks, keep-together, bibliography style and hanging indent, figures numbered in mention order, and that the two editions are genuinely different documents |
| `tests/test_paper_numbers.py` | 579 | one assertion per printed occurrence of a number that has an output key, in the two v1.2.0 editions (`paper_numbers.json`: 157 numbers, 574 occurrences; constants of the configuration, quoted literature figures, curve readings and archival-notebook values have no output key and are not covered): the output value, rendered in the printed shape (decimals, percent, sign, thousands separator, omitted leading zero, comma or point), equals the printed text, and the printed text appears in the published DOCX of its edition, as a standalone number anywhere in the document, at least as many times as it is registered (the Spanish and Italian editions, translations of the pt-BR one, are checked against the pt-BR values); the recorded hashes of scripts and outputs are unchanged |
| `tests/test_brand.py` | 246 | every number drawn on the README artwork (banner, finding cards, results chart; five languages) is a number the paper prints, in the locale of the language, and equals the committed output value rendered in the same shape; the 30 SVG and 2 lockup PNG files exist; regenerating the artwork twice gives identical files, equal to the committed ones (skipped without matplotlib 3.11 or newer); `docs/findings.md` restates the same values |
| `tests/test_family_thresholds.py` | 17 | the post hoc comparison of the threshold gain with the gaps between model families, recomputed from the saved scores and matched with the READMEs |

The version in `CITATION.cff`, `codemeta.json`, `.zenodo.json` and `pyproject.toml` changes in the release
commit itself; this tree is release 1.2.1, tag `v1.2.1`.

## What cannot be fixed inside this package

`runs/20260704T204343Z/checksums.sha256` seals the scripts themselves. Editing a
sealed script without re-running the experiment breaks the data-to-results
chain, so the following are **declared debt, scheduled for the next re-run**
rather than patched out of band (file by file in
[`docs/code-reference.md`](docs/code-reference.md)):

- The dead `datahub.io` mirror in `scripts/get_data.py` (the primary mirror
  answers `200`; the script tries them in order, so replication is unaffected).
- Docstring coverage at 63.8% (30 of 47 definitions) and 25 `ruff` findings, all inside
  the seven sealed scripts (measured 2026-11-30), reported by an informational CI job
  rather than enforced.
- `scripts/make_run.py` hardcodes the authoring repository in the manifest's
  `git.repository_url`, so the sealed run record names the private repository
  and internal path where the experiment was executed on 2026-07-04. That is the
  literal provenance of the seal, preserved verbatim rather than rewritten after
  the fact; the field will record this public repository from the next run on.
