<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 0002. Version 1.2.0 never edits a sealed file

- **Date:** 2026-12-01
- **Status:** Accepted

## Context and problem

The published results come from one run, `runs/20260704T204343Z`, whose 37 files (scripts, configuration, outputs,
figures and manifest) are sealed by [`checksums.sha256`](../../runs/20260704T204343Z/checksums.sha256). The paper
and the earlier versions (1.0.0 to 1.1.0) rest on that seal. Some sealed files carry known imperfections: lint
findings, incomplete docstrings, a dead download mirror and the authoring repository recorded in the manifest.

## Decision

- Version 1.2.0 adds files, and it stops shipping `CHANGELOG.md` and `ROADMAP.md`
  ([0008](0008-change-history-and-roadmap-are-not-shipped.md)) and `schema/dataset_schema.md`; it never edits a sealed file. None of the 37 sealed
  files is edited, and neither is anything under `output/v120/`, which has its own seal ([0003](0003-the-section-6.7-no-reweighting-arm-is-post-hoc-and-additional.md)).
- The imperfections inside sealed files are declared, with where they are and how they were measured, in
  [`docs/code-reference.md`](../code-reference.md) (section "Declared debt"). They are paid only by a new sealed run,
  never by an edit that leaves the old seal stale.
- CI verifies both seals on every push (`shasum -a 256 -c`).

## Alternatives considered

- **Fix the sealed scripts in place and re-hash.** Rejected: the published results would then no longer match the
  scripts that produced them, and the seal would prove nothing.
- **Re-run everything for 1.2.0.** Rejected for this version: the results would be new results, and the paper
  reports the existing ones.

## Consequences

Documentation quality of the sealed scripts is lower than that of the rest of the package, and this is stated
openly. The informational lint job ([0007](0007-ci-lint-job-is-informational-the-other-checks-block.md))
reports it without inviting a chain-breaking fix.
