<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 0004. Archival notebook: execution-account metadata removed, no SPDX header

- **Date:** 2026-12-01
- **Status:** Accepted

## Context and problem

`docs/source/estudo_caso_fraude_cartao_pytorch_v3p2_final_full.ipynb` is the original notebook the study started
from, kept as archival material. Its cell metadata carried the display name and user id of the account that ran it
in the notebook service. The paper prints the notebook's SHA-256, so any later edit changes a printed number.

## Decision

- Version 1.2.0 removes the execution-account metadata (the `executionInfo.user` fields of the cells) and one
  licence line of the opening cell. Code cells and outputs are unchanged.
- The new SHA-256, `76301a2dfbb79ff8fc69396882bf751eb5708512936f72d78b4b8912dc317b99`, is the one printed in the
  paper and recorded in [`paper_numbers.json`](../../paper_numbers.json) (id `sha.notebook`).
- The notebook carries no SPDX header, because adding one would change the hash printed in the paper. Its licence
  (Apache-2.0) is assigned by [`REUSE.toml`](../../REUSE.toml).

## Alternatives considered

- **Keep the original file.** Rejected: it publishes account data that serves no scientific purpose.
- **Add an SPDX cell and reprint the hash.** Rejected: the hash is part of the registered text of the paper.

## Consequences

The notebook is the one code file without an inline header; [`docs/code-reference.md`](../code-reference.md) says
so. The hash printed in the 1.2.0 paper is the hash of the file as it is now.
