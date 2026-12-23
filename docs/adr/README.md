<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Architecture decision records

Each record states one decision that shaped this package: the context, the decision, the alternatives it rules out
and what follows from it. Format: short MADR. Records are not rewritten; a later decision that replaces one is a new
record that says so. The records of version 1.2.0 were written on 2026-12-01 from the repository as it stands, so the
alternatives are reconstructed, not minutes of a deliberation.

| No. | Decision | Date | Status |
|---|---|---|---|
| [0001](0001-dual-licensing-code-apache-text-and-data-cc-by.md) | Dual licensing: Apache-2.0 for code, CC-BY-4.0 for text, figures and output data | 2026-12-01 | Accepted |
| [0002](0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md) | Version 1.2.0 never edits a sealed file | 2026-12-01 | Accepted |
| [0003](0003-the-section-6.7-no-reweighting-arm-is-post-hoc-and-additional.md) | The section 6.7 no-reweighting arm is post hoc and additional | 2026-12-01 | Accepted |
| [0004](0004-archival-notebook-without-execution-account-metadata-and-without-spdx-header.md) | Archival notebook: execution-account metadata removed, no SPDX header | 2026-12-01 | Accepted |
| [0005](0005-published-tags-are-not-rewritten.md) | History of published tags is not rewritten | 2026-12-01 | Accepted |
| [0006](0006-every-number-printed-in-the-paper-is-an-assertion.md) | Every number printed in the paper is an assertion | 2026-12-01 | Accepted |
| [0007](0007-ci-lint-job-is-informational-the-other-checks-block.md) | The CI lint job is informational; tests, seals, paper numbers and REUSE block | 2026-12-01 | Accepted; lint half replaced by 0011 |
| [0008](0008-change-history-and-roadmap-are-not-shipped.md) | Change history and roadmap are not shipped in the public package | 2026-12-01 | Accepted |
| [0009](0009-security-baseline-and-protected-main.md) | Security baseline and a protected main branch | 2026-12-21 | Accepted |
| [0010](0010-community-health-files-and-a-private-conduct-channel.md) | Community-health files and a private conduct channel | 2026-12-22 | Accepted |
| [0011](0011-lint-blocks-on-unsealed-files-and-reports-the-sealed-debt.md) | Lint blocks on the unsealed files and reports the sealed debt | 2026-12-22 | Accepted |
| [0012](0012-the-pinned-environment-stays-a-newer-one-changes-the-numbers.md) | The pinned environment stays: a newer one changes the numbers | 2026-12-22 | Accepted |
| [0013](0013-readme-claims-limited-to-what-is-checked.md) | README claims limited to what the checks cover | 2026-12-23 | Accepted |
