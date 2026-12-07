<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 0001. Dual licensing: Apache-2.0 for code, CC-BY-4.0 for text, figures and output data

- **Date:** 2026-12-01
- **Status:** Accepted

## Context and problem

The package holds two kinds of material with different reuse needs: executable code and configuration, and
non-code content (paper text, figures, derived outputs, documentation). One licence fits neither well: a software
licence with patent terms suits code, and an attribution licence for creative and data content suits the rest.

## Decision

- Source code, configuration, metadata and the archival notebook are under Apache-2.0
  ([`LICENSE`](../../LICENSE), [`LICENSES/Apache-2.0.txt`](../../LICENSES/Apache-2.0.txt)).
- Paper text, figures, output data (`output/`) and documentation are under CC-BY-4.0
  ([`LICENSES/CC-BY-4.0.txt`](../../LICENSES/CC-BY-4.0.txt)).
- [`NOTICE`](../../NOTICE) states the split in words; [`REUSE.toml`](../../REUSE.toml) states it file by file,
  and `reuse lint` checks it in CI. Files that cannot carry an inline header (sealed files, see
  [0002](0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)) are covered by `REUSE.toml`.
- The third-party dataset is not redistributed (`NOTICE`).

## Alternatives considered

- **Apache-2.0 for everything.** Rejected: it is not designed for prose, figures or data.
- **CC-BY-4.0 for everything.** Rejected: Creative Commons advises against it for software.
- **MIT for code.** Rejected: Apache-2.0 adds an explicit patent grant and a clear notice mechanism.

## Consequences

Reusers of the code and of the paper's content each get a standard, machine-readable licence. Every new file needs
either an SPDX header or a `REUSE.toml` entry, or the CI lint fails.
