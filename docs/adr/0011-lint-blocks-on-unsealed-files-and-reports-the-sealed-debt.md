<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 0011. Lint blocks on the unsealed files and reports the sealed debt

- **Date:** 2026-12-22
- **Status:** Accepted. It replaces the lint half of [0007](0007-ci-lint-job-is-informational-the-other-checks-block.md).

## Context and problem

[0007](0007-ci-lint-job-is-informational-the-other-checks-block.md) made the whole lint job informational with
`continue-on-error: true`, because 25 `ruff` findings and a docstring coverage of 73.4% sit in the seven scripts sealed
by `runs/20260704T204343Z/checksums.sha256`. The same ADR names the alternative it did not adopt in 1.2.0: blocking
lint on the unsealed files only, "possible without touching the seals". With the flag on the whole job, a finding in a
new test or in `run_all.py` would also have passed unnoticed, and a crash of the tool would have looked green.

## Decision

- The job `lint` in [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml) blocks. It runs `ruff check`,
  `ruff format --check` and `interrogate` (100%) on every Python file and notebook except the seven sealed scripts and
  the archival notebook whose hash is fixed in `paper_numbers.json`
  ([0004](0004-archival-notebook-without-execution-account-metadata-and-without-spdx-header.md)). The rule set and
  the line length are the ones in `pyproject.toml`; nothing is loosened.
- The job `lint-sealed` reports the debt of the excluded files with `ruff check --exit-zero --statistics` and
  `interrogate --fail-under 0`. It has no `continue-on-error`: the findings do not fail it, a failure of the tool does.
- `colab/replication.ipynb`, the only unsealed file the formatter would have changed, is formatted.

## Alternatives considered

- **Keep `continue-on-error` on the whole job.** Rejected: it hides new findings and tool crashes.
- **Per-file ignores in `pyproject.toml` for the sealed scripts.** Rejected: it turns the debt invisible in the
  configuration instead of reporting it, which 0007 had already ruled out.
- **Fix the sealed scripts.** Rejected: it breaks the seal ([0002](0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)).

## Consequences

The 25 findings (4,450 Python lines in the repository, 0.56 per 100) and the docstring gap stay where they are, in
files that change only in a new sealed run; `lint-sealed` prints them on every push. Any new finding outside those
files fails the build.
