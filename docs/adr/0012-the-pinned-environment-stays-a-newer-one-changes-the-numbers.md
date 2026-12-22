<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 0012. The pinned environment stays: a newer one changes the numbers

- **Date:** 2026-12-22
- **Status:** Accepted

## Context and problem

`pip-audit -r requirements.lock --no-deps` on 2026-12-22 lists 102 distinct advisories: `filelock 3.29.5` (36),
`pillow 12.3.0` (43) and `torch 2.6.0` (23). 69 are rated medium or higher and have a fixed version (filelock 11,
pillow 42, torch 16; the 12 torch records without a rating were scored from their CVSS 3.1 vectors, 5.3 to 7.5).
`requirements.lock` is the environment of the sealed run ([0002](0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)),
so the question is whether a second, updated file reproduces the same numbers for people who install today.

## Measurement

The experiment `scripts/run_experiment.py` was run from a copy of the tree, on the same Mac and Python 3.11.18, in two
environments, and `output/results.json` (743 values) and `output/scores_test.npz` (ten arrays) were compared with the
sealed ones.

| Environment | Differing values | Score arrays equal |
|---|---|---|
| `requirements.lock` (torch 2.6.0) | 0 of 743 (not counting `runtime_seconds`) | 10 of 10 |
| direct pins unchanged, torch 2.16.0, pillow 13.0.0, filelock 4.7.0, setuptools 84.2.1 | 394 of 743 | 7 of 10 (MLP and autoencoder scores differ) |

The Logistic Regression and Isolation Forest scores are identical in both. Examples in the newer environment: MLP test
F1 at threshold 0.99 goes from 0.7895 to 0.7792, F-beta 2 at the validation threshold on test from 0.7789 to 0.7868.
The paper's conclusion does not rest on those decimals ([`REPRODUCIBILITY.md`](../../REPRODUCIBILITY.md), Track 2), but
the numbers the paper prints do. The newer environment still has one advisory without a fixed version (pillow,
CVE-2026-137940). torch 2.13 or later, needed for all torch advisories, was not tried separately.

## Decision

- Keep `requirements.lock` as it is and ship no second dependency file: it would print numbers that the paper does not.
- Say so in `REPRODUCIBILITY.md`, with the measurement.
- A release that wants a patched environment is a new version with a new sealed run, as 0002 already says.

## Alternatives considered

- **Ship `requirements-current.txt` with the patched versions.** Rejected: 394 values differ, so it would not
  reproduce the paper.
- **Bump the lock and reseal.** Rejected for this version: it rewrites the evidence.
- **Ignore the advisories.** Rejected: they are listed here, with the reason they are not acted on.

## Consequences

The advisories stay open against the lock. The code does not call the paths the advisories describe on untrusted
input: no `torch.load`, no `pickle`, and `PIL` opens only the repository's own logo image; `numpy.load` reads the
package's own score file. The Scorecard `Vulnerabilities` check and the OpenSSF answer for fixing vulnerabilities
within 60 days stay Unmet until a new sealed version.
