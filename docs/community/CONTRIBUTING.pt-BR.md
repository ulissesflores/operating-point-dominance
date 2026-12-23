<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Contribuir

[English](../../CONTRIBUTING.md) · **Português (Brasil)** · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Este repositório é o pacote de replicação de um artigo publicado. Issues são bem-vindas: um número que não confere,
uma leitura que os dados não sustentam, um script que falha na sua máquina. Indique o arquivo ou a seção do artigo,
o que você esperava e o comando que executou.

## Execute as verificações

```bash
python -m pytest -q
python verify_paper_numbers.py
```

Os testes não precisam de nenhum conjunto de dados, exceto nove que são ignorados sem `data/creditcard.csv` (baixe-o
com `python scripts/get_data.py`). O que pode e o que não pode ser reexecutado está em [`REPRODUCIBILITY.md`](../../REPRODUCIBILITY.md).

## Pull requests

Um pull request que altere o ambiente fixado (`requirements.txt`, `requirements.lock`) ou qualquer arquivo selado
(os listados em `runs/20260704T204343Z/checksums.sha256` e `output/v120/SHA256SUMS`) não entra em uma versão publicada.
Ele vai para uma nova versão, com uma nova execução selada, porque editá-los quebraria os selos
([ADR 0002](../adr/0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)).

Outras alterações (documentação, testes, código de infraestrutura) são bem-vindas. Mantenha `python -m pytest -q`,
`python verify_paper_numbers.py` e `reuse lint` passando.

Ao adicionar código novo, adicione um teste dele à suíte automática (`python -m pytest -q` coleta 872 testes); uma
mudança só de documentação não precisa.

As contribuições são licenciadas nos termos de [`NOTICE`](../../NOTICE): Apache-2.0 para o código, CC-BY-4.0 para texto e dados.

A participação é regida pelo [Código de Conduta](../../CODE_OF_CONDUCT.md).
