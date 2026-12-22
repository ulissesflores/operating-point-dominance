<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Contribuire

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · **Italiano** · [עברית](CONTRIBUTING.he.md)

Questo repository è il pacchetto di replicazione di un articolo pubblicato. Le issue sono benvenute: un numero che non
corrisponde, una lettura che i dati non supportano, uno script che fallisce sulla tua macchina. Indica il file o la
sezione dell'articolo, ciò che ti aspettavi e il comando che hai eseguito.

## Esegui i controlli

```bash
python -m pytest -q
python verify_paper_numbers.py
```

I test non richiedono alcun dataset, tranne nove che vengono saltati senza `data/creditcard.csv` (scaricalo con
`python scripts/get_data.py`). Ciò che si può e ciò che non si può rieseguire è descritto in [`REPRODUCIBILITY.md`](../../REPRODUCIBILITY.md).

## Pull request

Una pull request che modifica l'ambiente bloccato (`requirements.txt`, `requirements.lock`) o qualsiasi file sigillato
(quelli elencati in `runs/20260704T204343Z/checksums.sha256` e `output/v120/SHA256SUMS`) non entra in una versione
pubblicata. Confluisce in una nuova versione, con una nuova esecuzione sigillata, perché modificarli spezzerebbe i sigilli
([ADR 0002](../adr/0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)).

Altre modifiche (documentazione, test, codice di infrastruttura) sono benvenute. Fai in modo che `python -m pytest -q`,
`python verify_paper_numbers.py` e `reuse lint` continuino a passare.

Quando aggiungi codice nuovo, aggiungi un test per esso alla suite automatica (`python -m pytest -q` raccoglie 855 test);
una modifica che tocca solo la documentazione non ne ha bisogno.

I contributi sono rilasciati con le condizioni indicate in [`NOTICE`](../../NOTICE): Apache-2.0 per il codice, CC-BY-4.0 per testo e dati.

La partecipazione è regolata dal [Codice di Condotta](../../CODE_OF_CONDUCT.md).
