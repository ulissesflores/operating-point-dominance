<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 0003. The section 6.7 no-reweighting arm is post hoc and additional

- **Date:** 2026-12-01
- **Status:** Accepted

## Context and problem

Section 6.7 of the paper asks whether the main finding survives when the cost reweighting is removed. The question
arose after the protocol was sealed, so the analysis is not part of the sealed run. It is a post hoc analysis: no timestamped registration of the analysis exists, and the protocol itself was sealed on 2026-07-04.

## Decision

- The arm lives outside the sealed protocol: [`scripts/v120/noweight_arm.py`](../../scripts/v120/noweight_arm.py)
  writes only [`output/v120/noweight_arm.json`](../../output/v120/noweight_arm.json).
- It has its own seal, [`output/v120/SHA256SUMS`](../../output/v120/SHA256SUMS), covering the script and the output.
  The sealed run's checksum file is untouched.
- It reuses the partition, scaler, architectures, threshold rule, bootstrap and seeds of the sealed run and changes
  one thing, the removal of the reweighting. A control re-trains the reweighted MLP and must reproduce the sealed
  test F1 (`control_weighted_mlp.abs_diff`).
- The paper and [`REPRODUCIBILITY.md`](../../REPRODUCIBILITY.md) report it as additional, not confirmatory.

## Alternatives considered

- **Fold the arm into the sealed run.** Rejected: it would require a new run and would blur what the seal covers and
  what it does not.
- **Leave the analysis out.** Rejected: it changes how the main result should be read (without reweighting the
  threshold stops mattering), so readers need it, labelled for what it is.

## Consequences

The 6.7 numbers carry a weaker evidential status than the sealed ones, and the package says so. Re-running the arm
rewrites `runtime_seconds` and `environment`, so its output hash changes while the content does not.
