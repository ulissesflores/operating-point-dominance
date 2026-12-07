<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 0005. History of published tags is not rewritten

- **Date:** 2026-12-01
- **Status:** Accepted

## Context and problem

Tags v1.0.0, v1.0.1 and v1.1.0 are published, and each release is archived on Zenodo. Some files present in those
tags are no longer part of the package (for example change-history and roadmap files and a dataset schema file).
Removing them from history would be the thorough way to make them disappear.

## Decision

The history of the published tags is not rewritten. Files that left the tree are removed going forward, in the
next version.

## Alternatives considered

- **Rewrite history and move the tags.** Rejected: it would not remove the archived Zenodo copies, which are
  permanent, and it would break the published tags that readers and the DOI records point to.

## Consequences

Old tags still show files the current tree does not have. What each version contained is what its Zenodo record
and its tag show; the current tree does not claim to be a superset of them.
