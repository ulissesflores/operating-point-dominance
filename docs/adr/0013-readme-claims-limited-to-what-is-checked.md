<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 0013. README claims are limited to what the checks cover

- **Date:** 2026-12-23
- **Status:** Accepted

## Context and problem

A blind review of the five READMEs against the files found sentences wider than their evidence:

- "The threshold moves F1 far more than the choice of model" holds for the switch between the optimized MLP and LR. The
  gap between LR and Isolation Forest (0.639, or 0.574 with every cutoff searched) is larger than the threshold gain
  (0.545).
- "F1-optimal" named the Autoencoder and Isolation Forest rows. `percentile_threshold` searches 80 percentiles. Over
  every validation score, the best thresholds give test F1 of 0.571 and 0.244 instead of 0.531 and 0.179.
- The Isolation Forest precision is 34/305 = 0.111; the README printed 0.112.
- "Every number in the paper that comes from an output file" is 574 registered occurrences
  in the English and Portuguese editions, two of them the hash of the archival notebook.
- `python run_all.py` skips the 20-seed study and the arm without reweighting; each has its own flag.
- "Bit for bit" went beyond the record: the author reports that a second full run matched
  `output/results.json` except for `runtime_seconds`, and the outputs of that run are not kept here.
- CI runs on pushes to `main` and on pull requests, not on every push.

## Decision

The READMEs, the artwork and `REPRODUCIBILITY.md` state the measured scope. The published scores do not change. No
sealed file is edited ([0002](0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)).
`scripts/supplement/family_thresholds.py` computes the full search and the gaps between families from the saved scores;
`tests/test_family_thresholds.py` repeats the computation and checks the READMEs against it.

## Alternatives

- **Replace the percentile-grid scores with the full search.** Left for a new sealed run: it edits a sealed script.
- **Keep the sentences and add a note.** Rejected: a reader sees the opening first and the note last.

## Consequences

The percentile grid stays as a declared limit of the two anomaly detectors until a new sealed run.
