<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img src="assets/brand/banner-it-light.svg" width="100%" alt="Quando la soglia conta più del modello: ripesatura delle classi e dominanza del punto operativo nel rilevamento delle frodi con carte di pagamento">
</picture>

<h3>Con la ripesatura delle classi, portare la soglia dell'MLP da 0,5 all'ottimo di validazione cambia l'F1 di test di 0,545; passare dall'MLP alla LR lo cambia di 0,007. Tra le quattro famiglie di modelli, ciascuna al miglior taglio di validazione, la migliore e la peggiore differiscono di 0,574, più del guadagno della soglia. Un dataset, una suddivisione.</h3>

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

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

</div>

> [!IMPORTANT]
> **Risultato.** Su un benchmark di frodi con carte (ULB/Worldline), con la ripesatura delle classi, spostare la soglia
> dell'MLP da 0,5 all'ottimo di validazione porta l'F1 di test da **0,267 a 0,812**. MLP e LR ottimizzati differiscono di
> **−0,007** nell'F1, con un intervallo al 95% che include lo zero. I due effetti non sono commensurabili: la soglia corregge
> una configurazione sbagliata, l'architettura confronta alternative ottimizzate. Nell'AUC-PR, la metrica primaria, la LR ha
> un valore più alto, anch'esso con un intervallo che include lo zero. In un'analisi aggiuntiva fuori dal protocollo
> sigillato, senza ripesatura, il quadro si ribalta: la soglia conta appena e l'MLP batte la LR nell'F1. Gli intervalli sono
> nei risultati, più sotto.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/findings-it-dark.svg">
  <img src="assets/brand/findings-it-light.svg" width="100%" alt="Tre risultati. Con la ripesatura delle classi, la soglia di decisione dell'MLP sposta l'F1 di test da 0,267 a 0,5 a 0,812 all'ottimo di validazione. La differenza MLP meno LR è di -0,007 nell'F1 (intervallo al 95% da -0,055 a +0,042), e nell'AUC-PR la LR è davanti in tutti i 20 seed e nel 95,6% delle repliche bootstrap. Senza ripesatura, un'analisi aggiuntiva fuori dal protocollo sigillato, la soglia conta appena (F1 0,855 a 0,5, 0,847 all'ottimo) e l'MLP batte la LR di +0,097 nell'F1 (intervallo al 95% da +0,043 a +0,156).">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" width="100%" alt="Registrazione del terminale: i 37 file dell'esecuzione sigillata e i 2 file del ramo senza ripesatura superano le verifiche SHA-256; poi verify_paper_numbers.py confronta 574 occorrenze mappate di numeri dell'articolo con le rispettive uscite">
</picture>

## Articolo

**Quando la soglia conta più del modello: ripesatura delle classi e dominanza del punto operativo nel rilevamento delle frodi con carte di pagamento** (Codex Hash Research Laboratory, versione 1.2.1).

| Edizione | PDF | DOCX |
|---|---|---|
| **Italiano** | [**paper-final-it.pdf**](docs/paper/paper-final-it.pdf) | [docx](docs/paper/paper-final-it.docx) |
| English | [paper-final-en.pdf](docs/paper/paper-final-en.pdf) | [docx](docs/paper/paper-final-en.docx) |
| Português (Brasil) | [paper-final.pdf](docs/paper/paper-final.pdf) | [docx](docs/paper/paper-final.docx) |
| Español | [paper-final-es.pdf](docs/paper/paper-final-es.pdf) | [docx](docs/paper/paper-final-es.docx) |

Il titolo confronta la soglia con il passaggio tra MLP e LR. Non vale tra tutte e quattro le famiglie.

Stessi dati, stessi numeri in ogni edizione.

## Contributi dello studio

1. **Una scomposizione condizionale degli effetti.** Con un bootstrap appaiato (10.000 repliche) e uno studio
   della varianza di addestramento su 20 seed, separa ciò che il punto operativo e ciò che la famiglia di modelli
   apportano alla prestazione operativa, e mostra che la risposta dipende dalla ripesatura dei costi:
   la ripesatura accoppia soglia e architettura. Con la ripesatura, la soglia sposta l'F1 più del
   passaggio tra MLP e LR, e la LR è in testa nell'AUC-PR; senza, la soglia conta appena e l'MLP è in testa.
2. **Forense di protocollo.** Una vittoria apparente e statisticamente significativa dell'MLP (ΔF1 = +0,053, IC al 95%
   [+0,019; +0,093]) si rivela un **artefatto di una griglia di soglie troncata a 0,99** ereditata dal
   materiale precedente; e il test di robustezza alla prevalenza di quel materiale è confutato (un difetto di
   ricampionamento bloccava la prevalenza effettiva intorno allo 0,2%).
3. **Un protocollo verificabile e senza fuga di dati.** Scaler adattato solo sulla partizione di addestramento, ripesatura
   dei costi (senza sovracampionamento sintetico), soglia scelta solo sulla validazione, dati ancorati a SHA-256,
   risultati scientifici ripetuti in una seconda esecuzione completa, e **test che confrontano 574 occorrenze
   registrate di 157 valori dell'articolo**, nelle edizioni inglese e portoghese, con le rispettive uscite;
   le costanti di configurazione, le cifre citate dalla letteratura e i valori del notebook d'archivio
   figurano in `paper_numbers.json` come non coperti.

## In sintesi

| Voce | Valore |
|---|---|
| Dataset | ULB/Worldline `creditcard.csv` (284.807 transazioni; 0,173% di frodi; SHA-256 `76274b69…a89`), non ridistribuito |
| Partizione | Stratificata 70/15/15, seed 42 (199.364 / 42.721 / 42.722); 74 frodi nella partizione di test |
| Modelli | MLP 30-64-32-1 (BatchNorm, Dropout 0,2, `pos_weight` ≈ 578,5) · LR bilanciata · Autoencoder · Isolation Forest |
| Scelta della soglia | Solo sulla validazione; due regimi riportati (griglia censurata dello studio precedente + curva PR non censurata); griglia di percentili per Autoencoder e Isolation Forest |
| Inferenza | Bootstrap appaiato 10.000×; riaddestramento su 20 seed; precisione in forma chiusa con prevalenza variata |
| Ramo aggiuntivo (1.2.0) | Stesso protocollo senza `pos_weight`/`class_weight`; post hoc, sigillato a parte (`output/v120/`) |
| Determinismo | Thread singolo, algoritmi deterministici; due esecuzioni complete con risultati scientifici identici |

## Avvio rapido

Verificare i risultati pubblicati senza rieseguire nulla (circa un minuto):

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run_all.py --seals-only     # both SHA-256 seals
python verify_paper_numbers.py     # 574 mapped occurrences, against their outputs
pytest tests/ -q                   # 872 tests; 9 skipped without the dataset (scripts/get_data.py)
```

Uscita attesa:

```text
[seal] sealed run 20260704T204343Z: 37/37 OK (runs/20260704T204343Z/checksums.sha256)
[seal] v1.2.0 no-weight arm (section 6.7): 2/2 OK (output/v120/SHA256SUMS)
[hashes] 11 files; [numbers] 157 entries, 574 printed values
[OK] every mapped number matches its output
```

Alternativa senza installazione: il [notebook Colab](https://colab.research.google.com/github/ulissesflores/operating-point-dominance/blob/main/colab/replication.ipynb)
clona questo repository, esegue le stesse verifiche e la suite di test.

### Replica completa

`python run_all.py --with-multiseed --with-noweight` scarica e verifica i dati, riesegue l'esperimento, le figure e il manifesto
dell'esecuzione. Passo per passo:

1. `python scripts/get_data.py` — scarica `creditcard.csv` e **ne verifica lo SHA-256**; si interrompe se
   non coincide. Dei due mirror di questo script sigillato, quello di Google Cloud Storage ha risposto `200` e
   `datahub.io` ha risposto `404` quando sono stati provati il 2026-07-29; lo script li prova in ordine, quindi la replica
   non è toccata, e la voce morta resta perché modificare uno script sigillato romperebbe il sigillo.
2. `python scripts/run_experiment.py` — protocollo completo (4 modelli, 2 regimi di soglia, bootstrap
   appaiato, variazione di prevalenza in forma chiusa) -> `output/results.json`.
3. `python scripts/verify_original_priorshift_bug.py` — riproduzione forense delle due varianti dello stress test
   (difettosa vs. corretta) sugli score salvati.
4. `python scripts/multiseed_mlp.py --n-seeds 20` — varianza di addestramento dell'MLP (circa 25 min di CPU) ->
   `output/multiseed_mlp.json`.
5. `python scripts/v120/noweight_arm.py` — il ramo aggiuntivo senza ripesatura ->
   `output/v120/noweight_arm.json`.
6. `python scripts/make_figures.py && (cd scripts && python make_run.py)` — figure vettoriali e il contratto
   dell'esecuzione (`runs/<id>/manifest.json` + `checksums.sha256`).

Sulla piattaforma documentata, una seconda esecuzione completa ha ripetuto i risultati scientifici bit per bit; i tempi,
i registri dell'ambiente e i byte delle figure vettoriali possono differire. Che cosa dimostrano i sigilli, la portata
onesta dell'affermazione di determinismo e ciò che non si può rieseguire: [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Risultati

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/results-it-dark.svg">
  <img src="assets/brand/results-it-light.svg" width="100%" alt="F1 di test per modello e soglia. Con la ripesatura delle classi: MLP a 0,5, 0,267; MLP all'ottimo di validazione, 0,812; LR all'ottimo, 0,818; Autoencoder, 0,531; Isolation Forest, 0,179. Senza ripesatura, analisi aggiuntiva fuori dal protocollo sigillato: MLP a 0,5, 0,855; MLP all'ottimo, 0,847; LR all'ottimo, 0,750.">
</picture>

**Con la ripesatura delle classi (esecuzione sigillata, seed 42, partizione di test)**

| Modello, soglia | Precisione | Recall | F1 | AUC-PR |
|---|---|---|---|---|
| MLP, 0,5 (predefinita) | 0,157 | 0,878 | 0,267 | 0,745 |
| MLP, τ\* = 0,9994 | 0,875 | 0,757 | **0,812** | 0,745 |
| LR, τ\* ≈ 0,9999999976 | 0,931 | 0,730 | **0,818** | 0,792 |
| Autoencoder, miglior F1 di validazione sulla griglia di percentili | 0,769 | 0,405 | 0,531 | |
| Isolation Forest, miglior F1 di validazione sulla griglia di percentili | 0,111 | 0,459 | 0,179 | |

Le ultime due righe usano il migliore di 80 percentili di validazione. Con la ricerca su tutti i valori di validazione, post hoc,
il loro F1 di test è 0,571 e 0,244 ([`output/supplement/family_thresholds.json`](output/supplement/family_thresholds.json)).

ΔF1 (MLP − LR) = −0,007 [−0,055; +0,042]: indistinguibile da zero. ΔAUC-PR = −0,047
[−0,111; +0,005]: LR davanti nel 95,6% delle repliche e in tutti i 20 seed. MLP sui 20 seed:
F1 0,815 ± 0,016, quindi la LR deterministica rientra nella variazione di addestramento dello stesso MLP.

**Senza ripesatura delle classi (analisi aggiuntiva, post hoc, sigillata in `output/v120/`)**

| Modello, soglia | F1 | AUC-PR |
|---|---|---|
| MLP, 0,5 | 0,855 | 0,841 |
| MLP, ottimo di validazione | 0,847 | 0,841 |
| LR, 0,5 | 0,772 | 0,752 |
| LR, ottimo di validazione | 0,750 | 0,752 |

ΔF1 (MLP − LR) = +0,097 [+0,043; +0,156], MLP davanti in tutti i 20 seed. Numeri completi:
[`output/results.json`](output/results.json), [`output/multiseed_mlp.json`](output/multiseed_mlp.json),
[`output/v120/noweight_arm.json`](output/v120/noweight_arm.json); figure in
[`output/figures-en/`](output/figures-en/).

## Che cosa si afferma e che cosa no

**Si afferma.** Su questo benchmark, con questo protocollo: con la ripesatura delle classi, il punto operativo
sposta l'F1 dell'MLP molto più del passaggio tra MLP e LR ottimizzati, e la LR precede l'MLP nell'AUC-PR; senza ripesatura, la
soglia conta appena e l'MLP è in testa, quindi la conclusione è condizionata alla ripesatura; la
vittoria apparente dell'MLP con la griglia censurata è un artefatto di protocollo con spiegazione meccanica; il
test di robustezza alla prevalenza del materiale precedente è confutato da un difetto di ricampionamento; la pipeline è
deterministica sulla piattaforma documentata, dove una seconda esecuzione completa ha ripetuto i risultati scientifici.

**Non si afferma.** Che la soglia pesi più di qualunque cambio di famiglia di modelli: la migliore e la peggiore delle quattro
differiscono di 0,639 nell'F1, più del guadagno di 0,545 della soglia, e ancora di 0,574 con la ricerca completa. Nulla sul "rilevamento delle frodi in generale". Un dataset, due giorni del 2013,
anonimizzato con PCA, **74 frodi nella partizione di test**: gli intervalli sono ampi, e l'assenza di evidenza di una
differenza di F1 **non** è evidenza di equivalenza (uno scarto reale fino a circa ±0,05 nell'F1 è compatibile
con questi dati). Il rapporto tra soglia e architettura non è una misura di effetto commensurabile. Il
ramo senza ripesatura è post hoc. Non c'è partizione temporale, quindi nulla qui riguarda l'impiego in presenza di deriva.
L'identità numerica tra piattaforme **non** è affermata.

**Congelato.** Il dataset è esterno e fissato da SHA-256. I sette script, la configurazione e le
uscite dell'esecuzione pubblicata sono sigillati da `runs/20260704T204343Z/checksums.sha256`; la versione 1.2.0
non li modifica mai (vedi [ADR 0002](docs/adr/0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)).
Il debito dichiarato nei file sigillati è elencato in [`docs/code-reference.md`](docs/code-reference.md).

## Integrità

```bash
shasum -a 256 -c runs/20260704T204343Z/checksums.sha256   # 37 files: 7 scripts, config, manifest, 28 outputs
shasum -a 256 -c output/v120/SHA256SUMS                     # 2 files: the no-reweighting arm and its output
python verify_paper_numbers.py                              # 157 values, 574 printed occurrences
```

Su Linux, `sha256sum -c` fa lo stesso. La CI esegue queste verifiche, i test e `reuse lint` a ogni push su `main` e nelle pull request,
in un checkout pulito, come job bloccanti; le decisioni di architettura sono registrate in [`docs/adr/`](docs/adr/).

## Struttura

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

## Autore

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores** — CTO e ricercatore capo, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com) ·
[Pagina di questo repository](https://ulissesflores.com/it/repositorios/operating-point-dominance)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](https://lattes.cnpq.br/6905246706890561)

## Citazione

Citare il DOI del concetto [`10.5281/zenodo.21708708`](https://doi.org/10.5281/zenodo.21708708): copre
tutte le versioni e punta sempre all'ultima release. Ogni release ha anche un proprio DOI di versione,
elencato nel record di Zenodo.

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

Metadati leggibili da macchina: [`CITATION.cff`](CITATION.cff) · [`codemeta.json`](codemeta.json) ·
[`.zenodo.json`](.zenodo.json).

## Licenza

- **Codice** (`scripts/`, `tests/`, `run_all.py`, `verify_paper_numbers.py`, `assets/brand/make_brand.py`): [Apache-2.0](LICENSE)
- **Contenuto** (articolo, figure, documentazione, grafica): [CC BY 4.0](LICENSES/CC-BY-4.0.txt)
- **Marchio del laboratorio** (`assets/brand/lab-lockup-*.png`): non concesso in licenza per il riuso; vedi [`NOTICE`](NOTICE)

La licenza per singolo file segue [REUSE](https://reuse.software/) ([`REUSE.toml`](REUSE.toml)).

## Riferimenti di ancoraggio

Voci esatte dell'elenco bibliografico dell'articolo (APA 7).

- Abdelhamid, M., & Desai, A. (2024). *Balancing the scales: A comprehensive study on tackling class imbalance in binary classification*. arXiv. https://doi.org/10.48550/arXiv.2409.19751
- Bouthillier, X., Delaunay, P., Bronzi, M., Trofimov, A., Nichyporuk, B., Szeto, J., Mohammadi Sepahvand, N., Raff, E., Madan, K., Voleti, V., Ebrahimi Kahou, S., Michalski, V., Serdyuk, D., Arbel, T., Pal, C., Varoquaux, G., & Vincent, P. (2021). Accounting for variance in machine learning benchmarks. *Proceedings of Machine Learning and Systems, 3*. https://doi.org/10.48550/arXiv.2103.03098
- Hand, D. J. (2006). Classifier technology and the illusion of progress. *Statistical Science, 21*(1), 1–14. https://doi.org/10.1214/088342306000000060
- Hayat, K., & Magnier, B. (2025). Data leakage and deceptive performance: A critical examination of credit card fraud detection methodologies. *Mathematics, 13*(16), Article 2563. https://doi.org/10.3390/math13162563
- van den Goorbergh, R., van Smeden, M., Timmerman, D., & Van Calster, B. (2022). The harm of class imbalance corrections for risk prediction models: Illustration and simulation using logistic regression. *Journal of the American Medical Informatics Association, 29*(9), 1525–1534. https://doi.org/10.1093/jamia/ocac093

**Correzione.** Il README della versione 1.2.1 diceva che la soglia sposta l'F1 "molto più" della scelta del modello. Vale per MLP contro LR; tra le quattro famiglie, il divario supera il guadagno della soglia. Chiamava inoltre ottimali i tagli per percentile e riportava precisione 0,112 invece di 0,111. I risultati sigillati non cambiano.
