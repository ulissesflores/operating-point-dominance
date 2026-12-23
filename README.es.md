<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img src="assets/brand/banner-es-light.svg" width="100%" alt="Cuando el umbral importa más que el modelo: reponderación de clases y dominancia del punto de operación en la detección de fraude con tarjetas">
</picture>

<h3>Con reponderación de clases, llevar el umbral del MLP de 0,5 al óptimo de validación cambia el F1 de prueba en 0,545; cambiar el MLP por la LR lo cambia en 0,007. Entre las cuatro familias de modelos, cada una en su mejor corte de validación, la mejor y la peor difieren en 0,574, más que la ganancia del umbral. Una base, una división.</h3>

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

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

</div>

> [!IMPORTANT]
> **Hallazgo.** En un benchmark de fraude con tarjetas (ULB/Worldline), con reponderación de clases, mover el umbral del
> MLP de 0,5 al óptimo de validación eleva el F1 de prueba de **0,267 a 0,812**. MLP y LR optimizados difieren en **−0,007**
> en F1, con un intervalo del 95% que incluye el cero. Los dos efectos no son conmensurables: el umbral corrige una
> configuración errónea, la arquitectura compara alternativas optimizadas. En AUC-PR, la métrica primaria, la LR obtiene un
> valor mayor, también con un intervalo que incluye el cero. En un análisis adicional fuera del protocolo sellado, sin
> reponderación, el panorama se invierte: el umbral apenas importa y el MLP supera a la LR en F1. Los intervalos están en
> los resultados, más abajo.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/findings-es-dark.svg">
  <img src="assets/brand/findings-es-light.svg" width="100%" alt="Tres hallazgos. Con reponderación de clases, el umbral de decisión del MLP mueve el F1 de prueba de 0,267 en 0,5 a 0,812 en el óptimo de validación. La diferencia MLP menos LR es de -0,007 en F1 (intervalo del 95% de -0,055 a +0,042), y en AUC-PR la LR va por delante en las 20 semillas y en el 95,6% de las réplicas de bootstrap. Sin reponderación, un análisis adicional fuera del protocolo sellado, el umbral apenas importa (F1 0,855 en 0,5, 0,847 en el óptimo) y el MLP supera a la LR por +0,097 en F1 (intervalo del 95% de +0,043 a +0,156).">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" width="100%" alt="Grabación de terminal: los 37 archivos de la ejecución sellada y los 2 archivos del brazo sin reponderación pasan sus verificaciones SHA-256; luego verify_paper_numbers.py comprueba 574 apariciones mapeadas de números del artículo con sus salidas">
</picture>

## Artículo

**Cuando el umbral importa más que el modelo: reponderación de clases y dominancia del punto de operación en la detección de fraude con tarjetas** (Codex Hash Research Laboratory, versión 1.2.1).

| Edición | PDF | DOCX |
|---|---|---|
| **Español** | [**paper-final-es.pdf**](docs/paper/paper-final-es.pdf) | [docx](docs/paper/paper-final-es.docx) |
| English | [paper-final-en.pdf](docs/paper/paper-final-en.pdf) | [docx](docs/paper/paper-final-en.docx) |
| Português (Brasil) | [paper-final.pdf](docs/paper/paper-final.pdf) | [docx](docs/paper/paper-final.docx) |
| Italiano | [paper-final-it.pdf](docs/paper/paper-final-it.pdf) | [docx](docs/paper/paper-final-it.docx) |

El título compara el umbral con el cambio entre MLP y LR. No vale entre las cuatro familias.

Mismos datos, mismos números en todas las ediciones.

## Qué aporta

1. **Una descomposición condicional de efectos.** Con bootstrap pareado (10.000 réplicas) y un estudio de
   varianza de entrenamiento con 20 semillas, separa lo que aportan el punto de operación y la familia de modelos
   al desempeño operativo, y muestra que la respuesta depende de la reponderación de costos:
   la reponderación acopla umbral y arquitectura. Con reponderación, el umbral mueve el F1 más que el
   cambio entre MLP y LR, y la LR lidera en AUC-PR; sin ella, el umbral apenas importa y el MLP lidera.
2. **Forense de protocolo.** Una victoria aparente y estadísticamente significativa del MLP (ΔF1 = +0,053, IC del 95%
   [+0,019; +0,093]) resulta ser un **artefacto de una malla de umbrales truncada en 0,99** heredada del
   material precedente; y la prueba de robustez a la prevalencia de ese material queda refutada (un defecto de
   remuestreo fijó la prevalencia efectiva en torno al 0,2%).
3. **Un protocolo auditable y sin fuga de datos.** Scaler ajustado solo en la partición de entrenamiento, reponderación
   de costos (sin sobremuestreo sintético), umbral elegido solo en validación, datos anclados en SHA-256,
   resultados científicos repetidos en una segunda ejecución completa, y **pruebas que comparan 574 apariciones
   registradas de 157 valores del artículo**, en las ediciones en inglés y portugués, con sus salidas;
   las constantes de configuración, las cifras citadas de la literatura y los valores del cuaderno de
   archivo figuran en `paper_numbers.json` como no cubiertos.

## De un vistazo

| Elemento | Valor |
|---|---|
| Conjunto de datos | ULB/Worldline `creditcard.csv` (284.807 transacciones; 0,173% de fraude; SHA-256 `76274b69…a89`), no redistribuido |
| Partición | Estratificada 70/15/15, semilla 42 (199.364 / 42.721 / 42.722); 74 fraudes en la partición de prueba |
| Modelos | MLP 30-64-32-1 (BatchNorm, Dropout 0,2, `pos_weight` ≈ 578,5) · LR balanceada · Autoencoder · Isolation Forest |
| Elección del umbral | Solo en validación; se reportan dos regímenes (malla censurada del estudio precedente + curva PR sin censura); malla de percentiles para Autoencoder e Isolation Forest |
| Inferencia | Bootstrap pareado 10.000×; reentrenamiento con 20 semillas; precisión en forma cerrada bajo cambio de prevalencia |
| Brazo adicional (1.2.0) | Mismo protocolo sin `pos_weight`/`class_weight`; post hoc, sellado por separado (`output/v120/`) |
| Determinismo | Un solo hilo, algoritmos deterministas; dos ejecuciones completas con resultados científicos idénticos |

## Inicio rápido

Verifique los resultados publicados sin reejecutar nada (cerca de un minuto):

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run_all.py --seals-only     # both SHA-256 seals
python verify_paper_numbers.py     # 574 mapped occurrences, against their outputs
pytest tests/ -q                   # 872 tests; 9 skipped without the dataset (scripts/get_data.py)
```

Salida esperada:

```text
[seal] sealed run 20260704T204343Z: 37/37 OK (runs/20260704T204343Z/checksums.sha256)
[seal] v1.2.0 no-weight arm (section 6.7): 2/2 OK (output/v120/SHA256SUMS)
[hashes] 11 files; [numbers] 157 entries, 574 printed values
[OK] every mapped number matches its output
```

Alternativa sin instalación: el [notebook de Colab](https://colab.research.google.com/github/ulissesflores/operating-point-dominance/blob/main/colab/replication.ipynb)
clona este repositorio, ejecuta las mismas verificaciones y la suite de pruebas.

### Replicación completa

`python run_all.py --with-multiseed --with-noweight` descarga y verifica los datos, vuelve a ejecutar el experimento, las figuras y el manifiesto
de la ejecución. Paso a paso:

1. `python scripts/get_data.py` — descarga `creditcard.csv` y **verifica su SHA-256**; aborta si
   no coincide. De los dos espejos de este script sellado, el de Google Cloud Storage respondió `200` y
   `datahub.io` respondió `404` al probarlos el 2026-07-29; el script los intenta en orden, así que la replicación
   no se ve afectada, y la entrada muerta se queda porque editar un script sellado rompería el sello.
2. `python scripts/run_experiment.py` — protocolo completo (4 modelos, 2 regímenes de umbral, bootstrap
   pareado, cambio de prevalencia en forma cerrada) -> `output/results.json`.
3. `python scripts/verify_original_priorshift_bug.py` — reproducción forense de las dos variantes de la prueba
   de estrés (defectuosa vs. corregida) sobre los scores guardados.
4. `python scripts/multiseed_mlp.py --n-seeds 20` — varianza de entrenamiento del MLP (unos 25 min de CPU) ->
   `output/multiseed_mlp.json`.
5. `python scripts/v120/noweight_arm.py` — el brazo adicional sin reponderación ->
   `output/v120/noweight_arm.json`.
6. `python scripts/make_figures.py && (cd scripts && python make_run.py)` — figuras vectoriales y el contrato
   de la ejecución (`runs/<id>/manifest.json` + `checksums.sha256`).

En la plataforma documentada, una segunda ejecución completa repitió los resultados científicos bit a bit; los tiempos,
los registros del entorno y los bytes de las figuras vectoriales pueden diferir. Lo que prueban los sellos, el alcance
honesto de la afirmación de determinismo y lo que no se puede reejecutar: [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Resultados

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/results-es-dark.svg">
  <img src="assets/brand/results-es-light.svg" width="100%" alt="F1 de prueba por modelo y umbral. Con reponderación de clases: MLP en 0,5, 0,267; MLP en el óptimo de validación, 0,812; LR en el óptimo, 0,818; Autoencoder, 0,531; Isolation Forest, 0,179. Sin reponderación, análisis adicional fuera del protocolo sellado: MLP en 0,5, 0,855; MLP en el óptimo, 0,847; LR en el óptimo, 0,750.">
</picture>

**Con reponderación de clases (ejecución sellada, semilla 42, partición de prueba)**

| Modelo, umbral | Precisión | Recall | F1 | AUC-PR |
|---|---|---|---|---|
| MLP, 0,5 (por defecto) | 0,157 | 0,878 | 0,267 | 0,745 |
| MLP, τ\* = 0,9994 | 0,875 | 0,757 | **0,812** | 0,745 |
| LR, τ\* ≈ 0,9999999976 | 0,931 | 0,730 | **0,818** | 0,792 |
| Autoencoder, mejor F1 de validación en la malla de percentiles | 0,769 | 0,405 | 0,531 | |
| Isolation Forest, mejor F1 de validación en la malla de percentiles | 0,111 | 0,459 | 0,179 | |

Las dos últimas filas usan el mejor de 80 percentiles de validación. Con búsqueda en todos los valores de validación, post hoc,
su F1 de prueba es 0,571 y 0,244 ([`output/supplement/family_thresholds.json`](output/supplement/family_thresholds.json)).

ΔF1 (MLP − LR) = −0,007 [−0,055; +0,042]: indistinguible de cero. ΔAUC-PR = −0,047
[−0,111; +0,005]: LR por delante en el 95,6% de las réplicas y en las 20 semillas. MLP en las 20 semillas:
F1 0,815 ± 0,016, de modo que la LR determinista cae dentro de la propia variación de entrenamiento del MLP.

**Sin reponderación de clases (análisis adicional, post hoc, sellado en `output/v120/`)**

| Modelo, umbral | F1 | AUC-PR |
|---|---|---|
| MLP, 0,5 | 0,855 | 0,841 |
| MLP, óptimo de validación | 0,847 | 0,841 |
| LR, 0,5 | 0,772 | 0,752 |
| LR, óptimo de validación | 0,750 | 0,752 |

ΔF1 (MLP − LR) = +0,097 [+0,043; +0,156], MLP por delante en las 20 semillas. Números completos:
[`output/results.json`](output/results.json), [`output/multiseed_mlp.json`](output/multiseed_mlp.json),
[`output/v120/noweight_arm.json`](output/v120/noweight_arm.json); figuras en
[`output/figures-en/`](output/figures-en/).

## Qué se afirma y qué no

**Se afirma.** En este benchmark, bajo este protocolo: con reponderación de clases, el punto de operación
mueve el F1 del MLP mucho más que el cambio entre MLP y LR optimizados, y la LR supera al MLP en AUC-PR; sin reponderación, el
umbral apenas importa y el MLP lidera, de modo que la conclusión es condicional a la reponderación; la
victoria aparente del MLP bajo la malla censurada es un artefacto de protocolo con explicación mecánica; la
prueba de robustez a la prevalencia del material precedente queda refutada por un defecto de remuestreo; el pipeline es
determinista en la plataforma documentada, donde una segunda ejecución completa repitió los resultados científicos.

**No se afirma.** Que el umbral pese más que cualquier cambio de familia de modelos: la mejor y la peor de las cuatro difieren en
0,639 en F1, más que la ganancia de 0,545 del umbral, y aún en 0,574 con la búsqueda completa. Nada sobre la "detección de fraude en general". Un conjunto de datos, dos días de 2013,
anonimizado por PCA, **74 fraudes en la partición de prueba**: los intervalos son amplios, y la ausencia de evidencia de una
diferencia de F1 **no** es evidencia de equivalencia (una brecha real de hasta unos ±0,05 en F1 es compatible
con estos datos). La razón entre umbral y arquitectura no es un tamaño de efecto conmensurable. El
brazo sin reponderación es post hoc. No hay partición temporal, así que nada aquí habla del despliegue bajo deriva.
La identidad numérica entre plataformas **no** se afirma.

**Congelado.** El conjunto de datos es externo y está fijado por SHA-256. Los siete scripts, la configuración y las
salidas de la ejecución publicada están sellados por `runs/20260704T204343Z/checksums.sha256`; la versión 1.2.0
nunca los edita (véase [ADR 0002](docs/adr/0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)).
La deuda declarada en archivos sellados figura en [`docs/code-reference.md`](docs/code-reference.md).

## Integridad

```bash
shasum -a 256 -c runs/20260704T204343Z/checksums.sha256   # 37 files: 7 scripts, config, manifest, 28 outputs
shasum -a 256 -c output/v120/SHA256SUMS                     # 2 files: the no-reweighting arm and its output
python verify_paper_numbers.py                              # 157 values, 574 printed occurrences
```

En Linux, `sha256sum -c` hace lo mismo. La CI ejecuta estas verificaciones, las pruebas y `reuse lint` en cada push a `main` y en pull requests,
en un checkout limpio, como jobs bloqueantes; las decisiones de arquitectura se registran en [`docs/adr/`](docs/adr/).

## Estructura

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

**Carlos Ulisses Flores** — CTO e investigador principal, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com) ·
[Página de este repositorio](https://ulissesflores.com/es/repositorios/operating-point-dominance)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](https://lattes.cnpq.br/6905246706890561)

## Cita

Cite el DOI del concepto [`10.5281/zenodo.21708708`](https://doi.org/10.5281/zenodo.21708708): abarca
todas las versiones y siempre apunta a la versión más reciente. Cada versión también tiene su propio DOI,
que figura en el registro de Zenodo.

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

Metadatos legibles por máquina: [`CITATION.cff`](CITATION.cff) · [`codemeta.json`](codemeta.json) ·
[`.zenodo.json`](.zenodo.json).

## Licencia

- **Código** (`scripts/`, `tests/`, `run_all.py`, `verify_paper_numbers.py`, `assets/brand/make_brand.py`): [Apache-2.0](LICENSE)
- **Contenido** (artículo, figuras, documentación, arte): [CC BY 4.0](LICENSES/CC-BY-4.0.txt)
- **Marca del laboratorio** (`assets/brand/lab-lockup-*.png`): sin licencia de reutilización; véase [`NOTICE`](NOTICE)

El licenciamiento por archivo sigue [REUSE](https://reuse.software/) ([`REUSE.toml`](REUSE.toml)).

## Referencias ancla

Entradas exactas de la lista de referencias del artículo (APA 7).

- Abdelhamid, M., & Desai, A. (2024). *Balancing the scales: A comprehensive study on tackling class imbalance in binary classification*. arXiv. https://doi.org/10.48550/arXiv.2409.19751
- Bouthillier, X., Delaunay, P., Bronzi, M., Trofimov, A., Nichyporuk, B., Szeto, J., Mohammadi Sepahvand, N., Raff, E., Madan, K., Voleti, V., Ebrahimi Kahou, S., Michalski, V., Serdyuk, D., Arbel, T., Pal, C., Varoquaux, G., & Vincent, P. (2021). Accounting for variance in machine learning benchmarks. *Proceedings of Machine Learning and Systems, 3*. https://doi.org/10.48550/arXiv.2103.03098
- Hand, D. J. (2006). Classifier technology and the illusion of progress. *Statistical Science, 21*(1), 1–14. https://doi.org/10.1214/088342306000000060
- Hayat, K., & Magnier, B. (2025). Data leakage and deceptive performance: A critical examination of credit card fraud detection methodologies. *Mathematics, 13*(16), Article 2563. https://doi.org/10.3390/math13162563
- van den Goorbergh, R., van Smeden, M., Timmerman, D., & Van Calster, B. (2022). The harm of class imbalance corrections for risk prediction models: Illustration and simulation using logistic regression. *Journal of the American Medical Informatics Association, 29*(9), 1525–1534. https://doi.org/10.1093/jamia/ocac093

**Corrección.** El README de la versión 1.2.1 decía que el umbral mueve el F1 "mucho más" que la elección del modelo. Eso vale para MLP frente a LR; entre las cuatro familias, la diferencia supera la ganancia del umbral. También llamaba óptimos a los cortes por percentil y daba precisión 0,112 en vez de 0,111. Los resultados sellados no cambian.
