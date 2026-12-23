<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img src="assets/brand/banner-pt-BR-light.svg" width="100%" alt="Quando o limiar importa mais que o modelo: reponderação de classe e dominância do ponto de operação na detecção de fraude em cartões">
</picture>

<h3>Com reponderação de classes, levar o limiar do MLP de 0,5 ao ótimo de validação muda o F1 de teste em 0,545; trocar o MLP pela LR muda em 0,007. Entre as quatro famílias de modelos, cada uma no melhor corte de validação, a melhor e a pior diferem em 0,574, mais que o ganho do limiar. Uma base, uma divisão.</h3>

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21708708.svg)](https://doi.org/10.5281/zenodo.21708708)
[![Code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](pyproject.toml)
[![Tests](https://img.shields.io/badge/tests-872-informational.svg)](tests/)
[![Seals](https://img.shields.io/badge/reproducible-SHA--256%20seals-informational.svg)](REPRODUCIBILITY.md)
[![CI](https://github.com/ulissesflores/operating-point-dominance/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/operating-point-dominance/actions/workflows/ci.yml)
[![REUSE status](https://api.reuse.software/badge/github.com/ulissesflores/operating-point-dominance)](https://api.reuse.software/info/github.com/ulissesflores/operating-point-dominance)
[![OpenSSF Scorecard](https://api.securityscorecards.dev/projects/github.com/ulissesflores/operating-point-dominance/badge)](https://securityscorecards.dev/viewer/?uri=github.com/ulissesflores/operating-point-dominance)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/operating-point-dominance/blob/main/colab/replication.ipynb)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18540/badge)](https://www.bestpractices.dev/projects/18540)

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

</div>

> [!IMPORTANT]
> **Achado.** Num benchmark de fraude em cartões (ULB/Worldline), com reponderação de classes, mover o limiar do MLP de 0,5
> para o ótimo de validação eleva o F1 de teste de **0,267 para 0,812**. MLP e LR otimizados diferem em **−0,007** no F1,
> com intervalo de 95% que inclui zero. Os dois efeitos não são comensuráveis: o limiar corrige uma configuração errada, a
> arquitetura compara alternativas otimizadas. Na AUC-PR, a métrica primária, a LR tem valor maior, também com intervalo que
> inclui zero. Numa análise adicional fora do protocolo selado, sem reponderação, o quadro se inverte: o limiar quase não
> importa e o MLP vence a LR no F1. Os intervalos estão nos resultados, abaixo.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/findings-pt-BR-dark.svg">
  <img src="assets/brand/findings-pt-BR-light.svg" width="100%" alt="Três achados. Com reponderação de classes, o limiar de decisão do MLP move o F1 de teste de 0,267 em 0,5 para 0,812 no ótimo de validação. A diferença MLP menos LR é de -0,007 no F1 (intervalo de 95% de -0,055 a +0,042), e na AUC-PR a LR está à frente nas 20 sementes e em 95,6% das réplicas de bootstrap. Sem reponderação, uma análise adicional fora do protocolo selado, o limiar quase não importa (F1 0,855 em 0,5, 0,847 no ótimo) e o MLP vence a LR por +0,097 no F1 (intervalo de 95% de +0,043 a +0,156).">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" width="100%" alt="Gravação de terminal: os 37 arquivos da execução selada e os 2 arquivos do braço sem reponderação passam nas verificações SHA-256; em seguida, verify_paper_numbers.py confere 574 ocorrências mapeadas de números do artigo com as saídas correspondentes">
</picture>

## Artigo

**Quando o limiar importa mais que o modelo: reponderação de classe e dominância do ponto de operação na detecção de fraude em cartões** (Codex Hash Research Laboratory, versão 1.2.1).

| Edição | PDF | DOCX |
|---|---|---|
| **Português (Brasil)** | [**paper-final.pdf**](docs/paper/paper-final.pdf) | [docx](docs/paper/paper-final.docx) |
| English | [paper-final-en.pdf](docs/paper/paper-final-en.pdf) | [docx](docs/paper/paper-final-en.docx) |
| Español | [paper-final-es.pdf](docs/paper/paper-final-es.pdf) | [docx](docs/paper/paper-final-es.docx) |
| Italiano | [paper-final-it.pdf](docs/paper/paper-final-it.pdf) | [docx](docs/paper/paper-final-it.docx) |

O título compara o limiar com a troca entre MLP e LR. Não vale entre as quatro famílias.

Mesmos dados, mesmos números em todas as edições.

## Contribuições do estudo

1. **Uma decomposição condicional de efeitos.** Com bootstrap pareado (10.000 réplicas) e um estudo de
   variância de treino com 20 sementes, separa o que o ponto de operação e o que a família de modelos
   contribuem para o desempenho operacional, e mostra que a resposta depende da reponderação de custos:
   a reponderação acopla limiar e arquitetura. Com reponderação, o limiar move o F1 mais que a
   troca entre MLP e LR, e a LR lidera na AUC-PR; sem ela, o limiar quase não importa e o MLP lidera.
2. **Forense de protocolo.** Uma vitória aparente e estatisticamente significativa do MLP (ΔF1 = +0,053, IC de 95%
   [+0,019; +0,093]) mostra-se um **artefato de uma grade de limiares truncada em 0,99** herdada do
   material precedente; e o teste de robustez à prevalência desse material é refutado (um defeito de
   reamostragem travou a prevalência efetiva em cerca de 0,2%).
3. **Um protocolo auditável e sem vazamento.** Scaler ajustado só na partição de treino, reponderação
   de custos (sem sobreamostragem sintética), limiar escolhido só na validação, dados ancorados em SHA-256,
   resultados científicos repetidos numa segunda execução completa, e **testes que comparam 574 ocorrências
   registradas de 157 valores do artigo**, nas edições em inglês e português, com as saídas correspondentes;
   constantes de configuração, números citados da literatura e valores do caderno de arquivo constam
   em `paper_numbers.json` como não cobertos.

## Em resumo

| Item | Valor |
|---|---|
| Conjunto de dados | ULB/Worldline `creditcard.csv` (284.807 transações; 0,173% de fraude; SHA-256 `76274b69…a89`), não redistribuído |
| Partição | Estratificada 70/15/15, semente 42 (199.364 / 42.721 / 42.722); 74 fraudes na partição de teste |
| Modelos | MLP 30-64-32-1 (BatchNorm, Dropout 0,2, `pos_weight` ≈ 578,5) · LR balanceada · Autoencoder · Isolation Forest |
| Escolha do limiar | Só na validação; dois regimes reportados (grade censurada do estudo precedente + curva PR não censurada); grade de percentis para Autoencoder e Isolation Forest |
| Inferência | Bootstrap pareado 10.000×; retreino com 20 sementes; precisão em forma fechada sob mudança de prevalência |
| Braço adicional (1.2.0) | Mesmo protocolo sem `pos_weight`/`class_weight`; post hoc, selado à parte (`output/v120/`) |
| Determinismo | Um único thread, algoritmos determinísticos; duas execuções completas com resultados científicos idênticos |

## Início rápido

Verifique os resultados publicados sem reexecutar nada (cerca de um minuto):

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run_all.py --seals-only     # both SHA-256 seals
python verify_paper_numbers.py     # 574 mapped occurrences, against their outputs
pytest tests/ -q                   # 872 tests; 9 skipped without the dataset (scripts/get_data.py)
```

Saída esperada:

```text
[seal] sealed run 20260704T204343Z: 37/37 OK (runs/20260704T204343Z/checksums.sha256)
[seal] v1.2.0 no-weight arm (section 6.7): 2/2 OK (output/v120/SHA256SUMS)
[hashes] 11 files; [numbers] 157 entries, 574 printed values
[OK] every mapped number matches its output
```

Alternativa sem instalação: o [notebook do Colab](https://colab.research.google.com/github/ulissesflores/operating-point-dominance/blob/main/colab/replication.ipynb)
clona este repositório, roda as mesmas verificações e a suíte de testes.

### Replicação completa

`python run_all.py --with-multiseed --with-noweight` baixa e verifica os dados, reexecuta o experimento, as figuras e o manifesto da
execução. Passo a passo:

1. `python scripts/get_data.py` — baixa `creditcard.csv` e **verifica seu SHA-256**; aborta se
   não bater. Dos dois espelhos deste script selado, o do Google Cloud Storage respondeu `200` e o
   `datahub.io` respondeu `404` quando testados em 2026-07-29; o script tenta em ordem, então a replicação
   não é afetada, e a entrada morta fica porque editar um script selado quebraria o selo.
2. `python scripts/run_experiment.py` — protocolo completo (4 modelos, 2 regimes de limiar, bootstrap
   pareado, mudança de prevalência em forma fechada) -> `output/results.json`.
3. `python scripts/verify_original_priorshift_bug.py` — reprodução forense das duas variantes do teste
   de estresse (defeituosa vs. corrigida) sobre os scores salvos.
4. `python scripts/multiseed_mlp.py --n-seeds 20` — variância de treino do MLP (cerca de 25 min de CPU) ->
   `output/multiseed_mlp.json`.
5. `python scripts/v120/noweight_arm.py` — o braço adicional sem reponderação ->
   `output/v120/noweight_arm.json`.
6. `python scripts/make_figures.py && (cd scripts && python make_run.py)` — figuras vetoriais e o contrato
   da execução (`runs/<id>/manifest.json` + `checksums.sha256`).

Na plataforma documentada, uma segunda execução completa repetiu os resultados científicos bit a bit; tempos, registros
do ambiente e os bytes das figuras vetoriais podem diferir. O que os selos provam, o alcance
honesto da afirmação de determinismo e o que não pode ser reexecutado: [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Resultados

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/results-pt-BR-dark.svg">
  <img src="assets/brand/results-pt-BR-light.svg" width="100%" alt="F1 de teste por modelo e limiar. Com reponderação de classes: MLP em 0,5, 0,267; MLP no ótimo de validação, 0,812; LR no ótimo, 0,818; Autoencoder, 0,531; Isolation Forest, 0,179. Sem reponderação, análise adicional fora do protocolo selado: MLP em 0,5, 0,855; MLP no ótimo, 0,847; LR no ótimo, 0,750.">
</picture>

**Com reponderação de classes (execução selada, semente 42, partição de teste)**

| Modelo, limiar | Precisão | Recall | F1 | AUC-PR |
|---|---|---|---|---|
| MLP, 0,5 (padrão) | 0,157 | 0,878 | 0,267 | 0,745 |
| MLP, τ\* = 0,9994 | 0,875 | 0,757 | **0,812** | 0,745 |
| LR, τ\* ≈ 0,9999999976 | 0,931 | 0,730 | **0,818** | 0,792 |
| Autoencoder, melhor F1 de validação na grade de percentis | 0,769 | 0,405 | 0,531 | |
| Isolation Forest, melhor F1 de validação na grade de percentis | 0,111 | 0,459 | 0,179 | |

As duas últimas linhas usam o melhor de 80 percentis de validação. Com busca em todos os valores de validação, post hoc, o F1
de teste delas é 0,571 e 0,244 ([`output/supplement/family_thresholds.json`](output/supplement/family_thresholds.json)).

ΔF1 (MLP − LR) = −0,007 [−0,055; +0,042]: indistinguível de zero. ΔAUC-PR = −0,047
[−0,111; +0,005]: LR à frente em 95,6% das réplicas e em todas as 20 sementes. MLP nas 20 sementes:
F1 0,815 ± 0,016, de modo que a LR determinística cai dentro da própria variação de treino do MLP.

**Sem reponderação de classes (análise adicional, post hoc, selada em `output/v120/`)**

| Modelo, limiar | F1 | AUC-PR |
|---|---|---|
| MLP, 0,5 | 0,855 | 0,841 |
| MLP, ótimo de validação | 0,847 | 0,841 |
| LR, 0,5 | 0,772 | 0,752 |
| LR, ótimo de validação | 0,750 | 0,752 |

ΔF1 (MLP − LR) = +0,097 [+0,043; +0,156], MLP à frente em todas as 20 sementes. Números completos:
[`output/results.json`](output/results.json), [`output/multiseed_mlp.json`](output/multiseed_mlp.json),
[`output/v120/noweight_arm.json`](output/v120/noweight_arm.json); figuras em
[`output/figures-en/`](output/figures-en/).

## O que é e o que não é afirmado

**Afirmado.** Neste benchmark, sob este protocolo: com reponderação de classes, o ponto de operação
move o F1 do MLP muito mais que a troca entre MLP e LR otimizados, e a LR lidera o MLP na AUC-PR; sem reponderação, o
limiar quase não importa e o MLP lidera, de modo que a conclusão é condicional à reponderação; a
vitória aparente do MLP sob a grade censurada é um artefato de protocolo com explicação mecânica; o
teste de robustez à prevalência do material precedente é refutado por um defeito de reamostragem; o pipeline é
determinístico na plataforma documentada, onde uma segunda execução completa repetiu os resultados científicos.

**Não afirmado.** Que o limiar pese mais que qualquer troca de família de modelos: a melhor e a pior das quatro diferem em
0,639 no F1, mais que o ganho de 0,545 do limiar, e ainda em 0,574 com a busca completa. Nada sobre "detecção de fraude em geral". Um conjunto de dados, dois dias de 2013,
anonimizado por PCA, **74 fraudes na partição de teste**: os intervalos são largos, e a ausência de evidência de uma
diferença de F1 **não** é evidência de equivalência (uma diferença real de até cerca de ±0,05 no F1 é compatível
com estes dados). A razão entre limiar e arquitetura não é um tamanho de efeito comensurável. O
braço sem reponderação é post hoc. Não há partição temporal, então nada aqui fala sobre implantação sob deriva.
Identidade numérica entre plataformas **não** é afirmada.

**Congelado.** O conjunto de dados é externo e fixado por SHA-256. Os sete scripts, a configuração e as
saídas da execução publicada são selados por `runs/20260704T204343Z/checksums.sha256`; a versão 1.2.0
nunca os edita (ver [ADR 0002](docs/adr/0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)).
A dívida declarada em arquivos selados está listada em [`docs/code-reference.md`](docs/code-reference.md).

## Integridade

```bash
shasum -a 256 -c runs/20260704T204343Z/checksums.sha256   # 37 files: 7 scripts, config, manifest, 28 outputs
shasum -a 256 -c output/v120/SHA256SUMS                     # 2 files: the no-reweighting arm and its output
python verify_paper_numbers.py                              # 157 values, 574 printed occurrences
```

No Linux, `sha256sum -c` faz o mesmo. A CI roda estas verificações, os testes e `reuse lint` a cada push no `main` e em pull requests,
em um checkout limpo, como jobs bloqueantes; as decisões de arquitetura estão registradas em [`docs/adr/`](docs/adr/).

## Estrutura

```text
README*.md              this file in 5 languages
docs/paper/             the paper in PDF and DOCX, one file per edition
docs/adr/               architecture decision records
docs/code-reference.md  file-by-file reference, including the sealed files
docs/findings.md        findings and sensitivity of version 1.2.0
docs/source/            archival notebook of the precedent study (execution-account metadata removed)
configs/run.json        main experiment settings and protocol parameters
scripts/                experiment, multi-seed, forensics, figures, run manifest, hashing
scripts/v120/           the additional no-reweighting arm
scripts/supplement/     post hoc comparison of the threshold gain with the gaps between families
output/                 results.json, raw scores, CSV tables, figures (PDF, SVG, PNG)
output/v120/            no-reweighting output + its SHA256SUMS
output/supplement/      its output, outside the seals
runs/<id>/              manifest.json + checksums.sha256 of the sealed run
paper_numbers.json      each paper number with an output key -> script -> output -> key
verify_paper_numbers.py checks paper_numbers.json against the outputs
tests/                  data, split and scaler reference checks, results, export, metadata, printed numbers, artwork numbers
colab/                  zero-setup replication notebook
assets/                 banner, finding cards, results chart, terminal recording
schema/                 run-manifest schema
LICENSES/               full licence texts
Dockerfile              image that runs the test suite (python:3.11-slim pinned by digest)
SECURITY.md             how to report a vulnerability
CONTRIBUTING.md         how to propose a change without touching the sealed files
```

## Autor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores** — CTO e pesquisador-chefe, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com) ·
[Página deste repositório](https://ulissesflores.com/repositorios/operating-point-dominance)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](https://lattes.cnpq.br/6905246706890561)

## Citação

Cite o DOI do conceito [`10.5281/zenodo.21708708`](https://doi.org/10.5281/zenodo.21708708): ele cobre
todas as versões e sempre aponta para a versão mais recente. Cada versão também tem seu próprio DOI,
listado no registro do Zenodo.

```bibtex
@misc{flores2026threshold,
  author    = {Flores, Carlos Ulisses},
  title     = {When the threshold matters more than the model: class reweighting and
               operating-point dominance in card fraud detection},
  year      = {2026},
  publisher = {Zenodo},
  note      = {Codex Hash Research Laboratory},
  doi       = {10.5281/zenodo.21708708},
  url       = {https://github.com/ulissesflores/operating-point-dominance},
}
```

Metadados legíveis por máquina: [`CITATION.cff`](CITATION.cff) · [`codemeta.json`](codemeta.json) ·
[`.zenodo.json`](.zenodo.json).

## Licença

- **Código** (`scripts/`, `tests/`, `run_all.py`, `verify_paper_numbers.py`, `assets/brand/make_brand.py`): [Apache-2.0](LICENSE)
- **Conteúdo** (artigo, figuras, documentação, arte): [CC BY 4.0](LICENSES/CC-BY-4.0.txt)
- **Marca do laboratório** (`assets/brand/lab-lockup-*.png`): sem licença de reuso; ver [`NOTICE`](NOTICE)

O licenciamento por arquivo segue o [REUSE](https://reuse.software/) ([`REUSE.toml`](REUSE.toml)).

## Referências-âncora

Entradas exatas da lista de referências do artigo (APA 7).

- Abdelhamid, M., & Desai, A. (2024). *Balancing the scales: A comprehensive study on tackling class imbalance in binary classification*. arXiv. https://doi.org/10.48550/arXiv.2409.19751
- Bouthillier, X., Delaunay, P., Bronzi, M., Trofimov, A., Nichyporuk, B., Szeto, J., Mohammadi Sepahvand, N., Raff, E., Madan, K., Voleti, V., Ebrahimi Kahou, S., Michalski, V., Serdyuk, D., Arbel, T., Pal, C., Varoquaux, G., & Vincent, P. (2021). Accounting for variance in machine learning benchmarks. *Proceedings of Machine Learning and Systems, 3*. https://doi.org/10.48550/arXiv.2103.03098
- Hand, D. J. (2006). Classifier technology and the illusion of progress. *Statistical Science, 21*(1), 1–14. https://doi.org/10.1214/088342306000000060
- Hayat, K., & Magnier, B. (2025). Data leakage and deceptive performance: A critical examination of credit card fraud detection methodologies. *Mathematics, 13*(16), Article 2563. https://doi.org/10.3390/math13162563
- van den Goorbergh, R., van Smeden, M., Timmerman, D., & Van Calster, B. (2022). The harm of class imbalance corrections for risk prediction models: Illustration and simulation using logistic regression. *Journal of the American Medical Informatics Association, 29*(9), 1525–1534. https://doi.org/10.1093/jamia/ocac093

**Correção.** O README da versão 1.2.1 dizia que o limiar move o F1 "muito mais" que a escolha do modelo. Isso vale para MLP contra LR; entre as quatro famílias, a diferença supera o ganho do limiar. Também chamava de ótimos os cortes por percentil e trazia precisão de 0,112 em vez de 0,111. Os resultados selados não mudam.
