<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Security policy

This repository is a replication package: code, derived data, a paper and tests. It runs no service and holds no
credentials. Reports are in scope when they concern the code or the data of the package.

## What to report

1. **Integrity.** A distributed file that does not match its seal (`runs/20260704T204343Z/checksums.sha256` or
   `output/v120/SHA256SUMS`), or a download script that accepts a file whose SHA-256 differs from the recorded one.
2. **Code.** A script that writes outside the repository, runs code from the data it reads, or leaks a secret.
3. **Data.** Anything in the distributed data or documents that exposes a person or private working material.

## How to report

Open a private GitHub Security Advisory on the repository
<https://github.com/ulissesflores/operating-point-dominance> (Security tab, "Report a vulnerability"). Do not open a
public issue for a vulnerability. Say which file and line, what it exposes or breaks, and how you found it.

## What happens next

A confirmed report is fixed in a new version. Versions already archived on Zenodo cannot be deleted, so the new
version states what changed.

## Supported versions

Only the latest version is corrected.
