<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 0006. Every number printed in the paper is an assertion

- **Date:** 2026-12-01
- **Status:** Accepted

## Context and problem

A paper with hundreds of figures drifts from its data through rounding, locale and transcription. Reviewers rarely
check each number, and the two language editions double the chance of a slip.

## Decision

- [`paper_numbers.json`](../../paper_numbers.json) lists every printed number that has an output key, in both
  editions, with the script, output file and key that produce it and the SHA-256 of both.
- [`tests/test_paper_numbers.py`](../../tests/test_paper_numbers.py) asserts one printed occurrence at a time: it
  renders the output value in the printed shape (decimals, percent, sign, separators, omitted leading zero, comma or
  point) and compares the strings.
- [`verify_paper_numbers.py`](../../verify_paper_numbers.py) runs the same checks without a test runner and also
  checks that the recorded hashes still match. CI runs both.
- Numbers with no output key (configuration constants, figures quoted from the literature, readings of curves, the
  archival notebook's values) are listed as not covered, with counts, in the `coverage` field.

## Alternatives considered

- **Manual proofreading only.** Rejected: it does not scale and does not survive the next edit.
- **Generate the paper text from the outputs.** Rejected: the text is written prose in two languages.

## Consequences

A change to an output or to the paper text that breaks agreement fails the tests. Coverage is bounded by what has an
output key, and the file says what is outside it.
