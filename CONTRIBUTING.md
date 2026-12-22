<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Contributing

**English** · [Português (Brasil)](docs/community/CONTRIBUTING.pt-BR.md) · [Español](docs/community/CONTRIBUTING.es.md) · [Italiano](docs/community/CONTRIBUTING.it.md) · [עברית](docs/community/CONTRIBUTING.he.md)

This repository is the replication package of a published paper. Issues are welcome: a number that does not match,
a reading the data do not support, a script that fails on your machine. Please give the file or the paper section,
what you expected and the command you ran.

## Run the checks

```bash
python -m pytest -q
python verify_paper_numbers.py
```

The tests need no dataset except nine that are skipped without `data/creditcard.csv` (fetch it with
`python scripts/get_data.py`). What can and cannot be re-run is in [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Pull requests

A pull request that changes the pinned environment (`requirements.txt`, `requirements.lock`) or any sealed file
(those listed in `runs/20260704T204343Z/checksums.sha256` and `output/v120/SHA256SUMS`) does not enter a published
version. It goes into a new version with a new sealed run, because editing them would break the seals
([ADR 0002](docs/adr/0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)).

Other changes (documentation, tests, infrastructure code) are welcome. Keep `python -m pytest -q`,
`python verify_paper_numbers.py` and `reuse lint` passing.

When you add new code, add a test for it to the automated suite (`python -m pytest -q` collects 855 tests); a change
that only touches documentation needs none.

Contributions are licensed under the terms in [`NOTICE`](NOTICE): Apache-2.0 for code, CC-BY-4.0 for text and data.

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
