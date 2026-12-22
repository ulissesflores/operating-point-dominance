<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 0007. The CI lint job is informational; tests, seals, paper numbers and REUSE block

- **Date:** 2026-12-01
- **Status:** Accepted; the lint half is replaced by [0011](0011-lint-blocks-on-unsealed-files-and-reports-the-sealed-debt.md)

## Context and problem

The seven sealed scripts have measured lint and docstring debt (`docs/code-reference.md`, "Declared debt"). A CI
job that fails on that debt would pressure contributors to fix the scripts in place, which breaks the seal
([0002](0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)).

## Decision

- The `quality` job in [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) runs `ruff` and `interrogate`
  with `continue-on-error: true`: it reports the debt and does not block.
- The `verify` job blocks: syntax check, dataset hash, the full test suite, both seals, the paper numbers and the
  REUSE lint.
- The files outside the sealed set are kept clean by convention and by the same report, not by a blocking gate.

## Alternatives considered

- **Blocking lint on everything.** Rejected: it would be red from the first commit and invite a chain-breaking fix.
- **Blocking lint on the unsealed files only.** Not adopted in 1.2.0; it is possible without touching the seals.
- **Exclude the sealed scripts from lint.** Rejected: hiding the debt is worse than reporting it.

## Consequences

The lint job is a status report, not a gate, so a reader must look at it to see the debt. The same numbers are in
`docs/code-reference.md` and are paid by the next sealed run.
