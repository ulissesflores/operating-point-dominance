<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 0008. Change history and roadmap are not shipped in the public package

- **Date:** 2026-12-01
- **Status:** Accepted

## Context and problem

Earlier tags shipped a change log and a roadmap. A running log of edits and plans describes work in progress, ages
quickly and invites readers to treat plans as promises.

## Decision

The package ships no `CHANGELOG` and no `ROADMAP`. The published state of each version is what its Zenodo record
and its tag show. Declared limitations of the current version live in [`REPRODUCIBILITY.md`](../../REPRODUCIBILITY.md)
and [`docs/code-reference.md`](../code-reference.md); decisions live in these records.

## Alternatives considered

- **Keep a change log.** Rejected: the tags and the DOI records already give the exact, immutable state of each
  version.
- **Keep a roadmap.** Rejected: it announces work that does not exist yet.

## Consequences

A reader who wants to know what changed between versions compares the tags. Decisions that explain a change are
recorded here, as dated records, not as a running list.
