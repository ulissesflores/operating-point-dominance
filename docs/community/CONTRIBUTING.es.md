<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Contribuir

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español** · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Este repositorio es el paquete de replicación de un artículo publicado. Los issues son bienvenidos: un número que no
coincide, una lectura que los datos no respaldan, un script que falla en tu máquina. Indica el archivo o la sección del
artículo, lo que esperabas y el comando que ejecutaste.

## Ejecuta las verificaciones

```bash
python -m pytest -q
python verify_paper_numbers.py
```

Las pruebas no necesitan ningún conjunto de datos, salvo nueve que se omiten sin `data/creditcard.csv` (descárgalo con
`python scripts/get_data.py`). Lo que se puede y lo que no se puede volver a ejecutar está en [`REPRODUCIBILITY.md`](../../REPRODUCIBILITY.md).

## Pull requests

Un pull request que modifique el entorno fijado (`requirements.txt`, `requirements.lock`) o cualquier archivo sellado
(los listados en `runs/20260704T204343Z/checksums.sha256` y `output/v120/SHA256SUMS`) no entra en una versión
publicada. Va a una nueva versión, con una nueva ejecución sellada, porque editarlos rompería los sellos
([ADR 0002](../adr/0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)).

Otros cambios (documentación, pruebas, código de infraestructura) son bienvenidos. Mantén en verde
`python -m pytest -q`, `python verify_paper_numbers.py` y `reuse lint`.

Al añadir código nuevo, añada una prueba para él a la suite automática (`python -m pytest -q` recoge 872 pruebas); un
cambio que solo toca la documentación no la necesita.

Las contribuciones se licencian en los términos de [`NOTICE`](../../NOTICE): Apache-2.0 para el código, CC-BY-4.0 para el texto y los datos.

La participación se rige por el [Código de Conducta](../../CODE_OF_CONDUCT.md).
