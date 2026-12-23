<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img src="assets/brand/banner-he-light.svg" width="100%" alt="כאשר הסף חשוב יותר מהמודל: שקלול מחדש של המחלקות ודומיננטיות של נקודת הפעולה בזיהוי הונאות בכרטיסי אשראי">
</picture>

<h3>עם שקלול מחדש של המחלקות, העברת הסף של ה־MLP מ־0.5 לאופטימום האימות משנה את ה־F1 במבחן ב־0.545; מעבר מ־MLP ל־LR משנה אותו ב־0.007. בין ארבע משפחות המודלים, כל אחת בסף האימות הטוב ביותר שלה, הטובה והגרועה נבדלות ב־0.574, יותר מהרווח מהסף. מערך נתונים אחד, חלוקה אחת.</h3>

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

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

</div>

> [!IMPORTANT]
> **ממצא.** במבחן השוואה אחד של הונאות בכרטיסי אשראי (ULB/Worldline), עם שקלול מחדש של המחלקות, הזזת הסף של ה־MLP
> מ־0.5 לאופטימום של קבוצת האימות מעלה את ה־F1 במבחן מ־**0.267 ל־0.812**. ה־MLP וה־LR המכוונים נבדלים ב־F1 ב־**<span dir="ltr">−0.007</span>**,
> עם רווח סמך של 95% שכולל אפס. שתי ההשפעות אינן ברות השוואה: הסף מתקן תצורה שגויה, והארכיטקטורה משווה חלופות מכוונות.
> ב־AUC-PR, המדד הראשי, ל־LR ערך גבוה יותר, גם הוא עם רווח שכולל אפס. בניתוח נוסף מחוץ לפרוטוקול החתום, ללא שקלול מחדש,
> התמונה מתהפכת: הסף כמעט אינו חשוב וה־MLP מנצח את ה־LR ב־F1. הרווחים מופיעים בתוצאות, בהמשך.

<div dir="rtl">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/findings-he-dark.svg">
  <img src="assets/brand/findings-he-light.svg" width="100%" alt="שלושה ממצאים. עם שקלול מחדש של המחלקות, סף ההחלטה של ה־MLP מזיז את ה־F1 במבחן מ־0.267 ב־0.5 ל־0.812 באופטימום של קבוצת האימות. הפער MLP פחות LR הוא -0.007 ב־F1 (רווח של 95% מ־-0.055 עד +0.042), וב־AUC-PR ה־LR מקדים בכל 20 הזרעים וב־95.6% מחזרות ה־bootstrap. ללא שקלול מחדש, ניתוח נוסף מחוץ לפרוטוקול החתום, הסף כמעט אינו חשוב (F1 של 0.855 ב־0.5, ו־0.847 באופטימום) וה־MLP מנצח את ה־LR ב־+0.097 ב־F1 (רווח של 95% מ־+0.043 עד +0.156).">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" width="100%" alt="הקלטת מסוף: 37 הקבצים של ההרצה החתומה ו־2 הקבצים של הזרוע ללא שקלול מחדש עוברים את בדיקות ה־SHA-256, ולאחר מכן verify_paper_numbers.py משווה 574 הופעות ממופות של מספרים במאמר לפלטים שלהן">
</picture>

## המאמר

**כאשר הסף חשוב יותר מהמודל: שקלול מחדש של המחלקות ודומיננטיות של נקודת הפעולה בזיהוי הונאות בכרטיסי אשראי** (Codex Hash Research Laboratory, גרסה 1.2.1).

| מהדורה | PDF | DOCX |
|---|---|---|
| **English** | [**paper-final-en.pdf**](docs/paper/paper-final-en.pdf) | [docx](docs/paper/paper-final-en.docx) |
| Português (Brasil) | [paper-final.pdf](docs/paper/paper-final.pdf) | [docx](docs/paper/paper-final.docx) |
| Español | [paper-final-es.pdf](docs/paper/paper-final-es.pdf) | [docx](docs/paper/paper-final-es.docx) |
| Italiano | [paper-final-it.pdf](docs/paper/paper-final-it.pdf) | [docx](docs/paper/paper-final-it.docx) |

הכותרת משווה את הסף למעבר בין MLP ל־LR. היא אינה תקפה בין כל ארבע המשפחות.

אותם נתונים ואותם מספרים בכל המהדורות.

## מה העבודה הזו תורמת

1. **פירוק מותנה של ההשפעות.** באמצעות bootstrap זוגי (10,000 חזרות) ומחקר של
   שונות האימון על 20 זרעים, העבודה מפרידה בין תרומת נקודת הפעולה לתרומת משפחת המודלים
   לביצועים התפעוליים, ומראה שהתשובה תלויה בשקלול העלויות מחדש:
   שקלול מחדש מצמיד את הסף לארכיטקטורה. עם שקלול מחדש הסף מזיז את ה־F1 יותר
   מהמעבר בין MLP ל־LR, וה־LR מוביל ב־AUC-PR; בלעדיו הסף כמעט אינו חשוב וה־MLP מוביל.
2. **פורנזיקה של פרוטוקול.** ניצחון לכאורה, מובהק סטטיסטית, של ה־MLP (<span dir="ltr">ΔF1 = +0.053</span>, רווח סמך של 95%
   <span dir="ltr">[+0.019, +0.093]</span>) מתברר כ**תוצר לוואי של רשת ספים שנחתכה ב־0.99**, שעברה בירושה מהחומר
   הקודם; ומבחן העמידות לשכיחות של אותו חומר נשלל (פגם בדגימה חוזרת
   נעל את השכיחות האפקטיבית על כ־0.2%).
3. **פרוטוקול הניתן לביקורת וללא דליפת נתונים.** ה־scaler הותאם על חלק האימון בלבד, שקלול
   העלויות מחדש (ללא דגימת־יתר סינתטית), הסף נבחר על קבוצת האימות בלבד, הנתונים מעוגנים ב־SHA-256,
   התוצאות המדעיות חזרו על עצמן בהרצה מלאה שנייה, ו**בדיקות משוות 574 הופעות רשומות
   של 157 ערכים מהמאמר**, במהדורות באנגלית ובפורטוגזית, לפלטים שלהן; קבועי תצורה, נתונים שצוטטו מהספרות
   וערכי המחברת הארכיונית מפורטים ב־`paper_numbers.json` כלא מכוסים.

## במבט אחד

| פריט | ערך |
|---|---|
| מערך נתונים | ULB/Worldline `creditcard.csv` (284,807 עסקאות; 0.173% הונאות; SHA-256 `76274b69…a89`), אינו מופץ מחדש |
| חלוקה | מרובדת 70/15/15, זרע 42 (199,364 / 42,721 / 42,722); 74 הונאות בחלק המבחן |
| מודלים | MLP 30-64-32-1 (BatchNorm, Dropout 0.2, `pos_weight` ≈ 578.5) · LR מאוזנת · Autoencoder · Isolation Forest |
| בחירת הסף | על קבוצת האימות בלבד; מדווחים שני משטרים (הרשת הקטומה של המחקר הקודם + עקומת PR ללא קטימה); רשת אחוזונים עבור Autoencoder ו־Isolation Forest |
| היסק | bootstrap זוגי 10,000×; אימון מחדש על 20 זרעים; דיוק בצורה סגורה תחת שינוי בשכיחות |
| זרוע נוספת (1.2.0) | אותו פרוטוקול ללא `pos_weight`/`class_weight`; post hoc, חתומה בנפרד (`output/v120/`) |
| דטרמיניזם | תהליכון יחיד, אלגוריתמים דטרמיניסטיים; שתי הרצות מלאות עם תוצאות מדעיות זהות |

## איך לבדוק

אימות התוצאות שפורסמו בלי להריץ דבר מחדש (כדקה):

</div>

<div dir="ltr">

```bash
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run_all.py --seals-only     # both SHA-256 seals
python verify_paper_numbers.py     # 574 mapped occurrences, against their outputs
pytest tests/ -q                   # 872 tests; 9 skipped without the dataset (scripts/get_data.py)
```

</div>

<div dir="rtl">

הפלט הצפוי:

</div>

<div dir="ltr">

```text
[seal] sealed run 20260704T204343Z: 37/37 OK (runs/20260704T204343Z/checksums.sha256)
[seal] v1.2.0 no-weight arm (section 6.7): 2/2 OK (output/v120/SHA256SUMS)
[hashes] 11 files; [numbers] 157 entries, 574 printed values
[OK] every mapped number matches its output
```

</div>

<div dir="rtl">

חלופה ללא התקנה: [מחברת ה־Colab](https://colab.research.google.com/github/ulissesflores/operating-point-dominance/blob/main/colab/replication.ipynb)
משכפלת את המאגר הזה, ומריצה את אותן בדיקות ואת חבילת הבדיקות.

### שחזור מלא

`python run_all.py --with-multiseed --with-noweight` מוריד ומאמת את הנתונים, ומריץ מחדש את הניסוי, את האיורים ואת מניפסט
ההרצה. צעד אחר צעד:

1. `python scripts/get_data.py` — מוריד את `creditcard.csv` ו**מאמת את ה־SHA-256 שלו**; נעצר אם
   אין התאמה. מבין שני העותקים בסקריפט החתום הזה, זה של Google Cloud Storage ענה `200`, ואילו
   `datahub.io` ענה `404` בבדיקה ב־2026-07-29; הסקריפט מנסה אותם לפי הסדר, ולכן השחזור
   אינו נפגע, והרשומה המתה נשארת כי עריכת סקריפט חתום תשבור את החותם.
2. `python scripts/run_experiment.py` — הפרוטוקול המלא (4 מודלים, 2 משטרי סף, bootstrap
   זוגי, שינוי שכיחות בצורה סגורה) -> `output/results.json`.
3. `python scripts/verify_original_priorshift_bug.py` — הרצה פורנזית חוזרת של שתי גרסאות מבחן
   הלחץ (פגומה מול מתוקנת) על הציונים השמורים.
4. `python scripts/multiseed_mlp.py --n-seeds 20` — שונות האימון של ה־MLP (כ־25 דקות CPU) ->
   `output/multiseed_mlp.json`.
5. `python scripts/v120/noweight_arm.py` — הזרוע הנוספת ללא שקלול מחדש ->
   `output/v120/noweight_arm.json`.
6. `python scripts/make_figures.py && (cd scripts && python make_run.py)` — איורים וקטוריים וחוזה
   ההרצה (`runs/<id>/manifest.json` + `checksums.sha256`).

בפלטפורמה המתועדת, הרצה מלאה שנייה חזרה על התוצאות המדעיות ביט לביט; זמני הריצה, רישומי הסביבה
והבתים של האיורים הווקטוריים עשויים להשתנות. מה החותמות מוכיחות, ההיקף
הכן של טענת הדטרמיניזם ומה שאי אפשר להריץ מחדש: [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## תוצאות

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/results-he-dark.svg">
  <img src="assets/brand/results-he-light.svg" width="100%" alt="F1 במבחן לפי מודל וסף. עם שקלול מחדש של המחלקות: MLP ב־0.5, 0.267; MLP באופטימום של קבוצת האימות, 0.812; LR באופטימום, 0.818; Autoencoder, 0.531; Isolation Forest, 0.179. ללא שקלול מחדש, ניתוח נוסף מחוץ לפרוטוקול החתום: MLP ב־0.5, 0.855; MLP באופטימום, 0.847; LR באופטימום, 0.750.">
</picture>

**עם שקלול מחדש של המחלקות (ההרצה החתומה, זרע 42, חלק המבחן)**

| מודל, סף | דיוק | רגישות | F1 | AUC-PR |
|---|---|---|---|---|
| MLP, 0.5 (ברירת מחדל) | 0.157 | 0.878 | 0.267 | 0.745 |
| MLP, τ\* = 0.9994 | 0.875 | 0.757 | **0.812** | 0.745 |
| LR, τ\* ≈ 0.9999999976 | 0.931 | 0.730 | **0.818** | 0.792 |
| Autoencoder, ה־F1 הטוב ביותר באימות על רשת האחוזונים | 0.769 | 0.405 | 0.531 | |
| Isolation Forest, ה־F1 הטוב ביותר באימות על רשת האחוזונים | 0.111 | 0.459 | 0.179 | |

שתי השורות האחרונות משתמשות בטוב ביותר מ־80 אחוזוני אימות. בחיפוש על כל ערכי האימות, לאחר מעשה, ה־F1 שלהן במבחן
הוא 0.571 ו־0.244 ([`output/supplement/family_thresholds.json`](output/supplement/family_thresholds.json)).

<span dir="ltr">ΔF1 (MLP − LR) = −0.007 [−0.055, +0.042]</span>: אינו ניתן להבחנה מאפס. <span dir="ltr">ΔAUC-PR = −0.047</span>
<span dir="ltr">[−0.111, +0.005]</span>: ה־LR מקדים ב־95.6% מהחזרות ובכל 20 הזרעים. ה־MLP על פני 20 זרעים:
F1 של <span dir="ltr">0.815 ± 0.016</span>, ולכן ה־LR הדטרמיניסטי נופל בתוך שונות האימון של ה־MLP עצמו.

**ללא שקלול מחדש של המחלקות (ניתוח נוסף, post hoc, חתום ב־`output/v120/`)**

| מודל, סף | F1 | AUC-PR |
|---|---|---|
| MLP, 0.5 | 0.855 | 0.841 |
| MLP, אופטימום קבוצת האימות | 0.847 | 0.841 |
| LR, 0.5 | 0.772 | 0.752 |
| LR, אופטימום קבוצת האימות | 0.750 | 0.752 |

<span dir="ltr">ΔF1 (MLP − LR) = +0.097 [+0.043, +0.156]</span>, ה־MLP מקדים בכל 20 הזרעים. המספרים המלאים:
[`output/results.json`](output/results.json), [`output/multiseed_mlp.json`](output/multiseed_mlp.json),
[`output/v120/noweight_arm.json`](output/v120/noweight_arm.json); איורים ב־
[`output/figures-en/`](output/figures-en/).

## מה נטען ומה אינו נטען

**נטען.** במבחן ההשוואה הזה, תחת הפרוטוקול הזה: עם שקלול מחדש של המחלקות, נקודת הפעולה
מזיזה את ה־F1 של ה־MLP הרבה יותר מהמעבר בין MLP ל־LR מכוונים, וה־LR מקדים את ה־MLP ב־AUC-PR; בלי שקלול מחדש,
הסף כמעט אינו חשוב וה־MLP מוביל, ולכן המסקנה מותנית בשקלול מחדש; ניצחון
ה־MLP לכאורה תחת הרשת הקטומה הוא תוצר לוואי של הפרוטוקול עם הסבר מכני; מבחן
העמידות לשכיחות של החומר הקודם נשלל בשל פגם בדגימה חוזרת; הצנרת
דטרמיניסטית בפלטפורמה המתועדת, שבה הרצה מלאה שנייה חזרה על התוצאות המדעיות.

**אינו נטען.** שהסף משפיע יותר מכל החלפה של משפחת מודלים: הטובה והגרועה מבין הארבע נבדלות ב־0.639 ב־F1,
יותר מהרווח של 0.545 מהסף, ועדיין ב־0.574 בחיפוש המלא. שום דבר על "זיהוי הונאות באופן כללי". מערך נתונים אחד, יומיים של 2013,
אנונימי באמצעות PCA, **74 הונאות בחלק המבחן**: הרווחים רחבים, והיעדר ראיה לפער ב־F1
**אינו** ראיה לשקילות (פער אמיתי של עד כ־±0.05 ב־F1 מתיישב
עם הנתונים האלה). היחס בין הסף לארכיטקטורה אינו גודל השפעה ברת השוואה. הזרוע
ללא שקלול מחדש היא post hoc. אין חלוקה זמנית, ולכן שום דבר כאן אינו אומר דבר על פריסה תחת סחיפה.
זהות מספרית בין פלטפורמות **אינה** נטענת.

**קפוא.** מערך הנתונים חיצוני ומקובע על ידי SHA-256. שבעת הסקריפטים, התצורה והפלטים
של ההרצה שפורסמה חתומים על ידי `runs/20260704T204343Z/checksums.sha256`; גרסה 1.2.0
אינה עורכת אותם לעולם (ראו [ADR 0002](docs/adr/0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)).
החוב המוצהר בקבצים החתומים מפורט ב־[`docs/code-reference.md`](docs/code-reference.md).

## שלמות

</div>

<div dir="ltr">

```bash
shasum -a 256 -c runs/20260704T204343Z/checksums.sha256   # 37 files: 7 scripts, config, manifest, 28 outputs
shasum -a 256 -c output/v120/SHA256SUMS                     # 2 files: the no-reweighting arm and its output
python verify_paper_numbers.py                              # 157 values, 574 printed occurrences
```

</div>

<div dir="rtl">

ב־Linux, `sha256sum -c` עושה את אותו הדבר. ה־CI מריץ את הבדיקות האלה, את הטסטים ואת `reuse lint` בכל push ל־`main` וב־pull requests,
ב־checkout נקי, כמשימות חוסמות; החלטות הארכיטקטורה מתועדות ב־[`docs/adr/`](docs/adr/).

## מה יש במאגר הזה

</div>

<div dir="ltr">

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

</div>

<div dir="rtl">

## מחבר

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores** — CTO וחוקר ראשי, Codex Hash Research Laboratory.

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com) ·
[העמוד של מאגר זה](https://ulissesflores.com/he/repositorios/operating-point-dominance)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](https://lattes.cnpq.br/6905246706890561)

## ציטוט

יש לצטט את ה־DOI של המושג [`10.5281/zenodo.21708708`](https://doi.org/10.5281/zenodo.21708708): הוא מכסה
את כל הגרסאות ותמיד מפנה לגרסה העדכנית ביותר. לכל גרסה יש גם DOI משלה,
המופיע ברשומת Zenodo.

</div>

<div dir="ltr">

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

</div>

<div dir="rtl">

מטא־נתונים קריאים למכונה: [`CITATION.cff`](CITATION.cff) · [`codemeta.json`](codemeta.json) ·
[`.zenodo.json`](.zenodo.json).

## רישיון

- **קוד** (`scripts/`, `tests/`, `run_all.py`, `verify_paper_numbers.py`, `assets/brand/make_brand.py`): [Apache-2.0](LICENSE)
- **תוכן** (מאמר, איורים, תיעוד, עיצוב): [CC BY 4.0](LICENSES/CC-BY-4.0.txt)
- **סימן המעבדה** (`assets/brand/lab-lockup-*.png`): אינו מורשה לשימוש חוזר; ראו [`NOTICE`](NOTICE)

הרישוי לכל קובץ נעשה לפי [REUSE](https://reuse.software/) ([`REUSE.toml`](REUSE.toml)).

## מקורות עוגן

הרשומות המדויקות מרשימת המקורות של המאמר (APA 7).

- Abdelhamid, M., & Desai, A. (2024). *Balancing the scales: A comprehensive study on tackling class imbalance in binary classification*. arXiv. https://doi.org/10.48550/arXiv.2409.19751
- Bouthillier, X., Delaunay, P., Bronzi, M., Trofimov, A., Nichyporuk, B., Szeto, J., Mohammadi Sepahvand, N., Raff, E., Madan, K., Voleti, V., Ebrahimi Kahou, S., Michalski, V., Serdyuk, D., Arbel, T., Pal, C., Varoquaux, G., & Vincent, P. (2021). Accounting for variance in machine learning benchmarks. *Proceedings of Machine Learning and Systems, 3*. https://doi.org/10.48550/arXiv.2103.03098
- Hand, D. J. (2006). Classifier technology and the illusion of progress. *Statistical Science, 21*(1), 1–14. https://doi.org/10.1214/088342306000000060
- Hayat, K., & Magnier, B. (2025). Data leakage and deceptive performance: A critical examination of credit card fraud detection methodologies. *Mathematics, 13*(16), Article 2563. https://doi.org/10.3390/math13162563
- van den Goorbergh, R., van Smeden, M., Timmerman, D., & Van Calster, B. (2022). The harm of class imbalance corrections for risk prediction models: Illustration and simulation using logistic regression. *Journal of the American Medical Informatics Association, 29*(9), 1525–1534. https://doi.org/10.1093/jamia/ocac093

**תיקון.** ה־README של גרסה 1.2.1 טען שהסף מזיז את ה־F1 "הרבה יותר" מבחירת המודל. זה נכון ל־MLP מול LR; בין ארבע המשפחות הפער גדול מהרווח מהסף. הוא גם כינה את ספי האחוזונים מיטביים והציג דיוק של 0.112 במקום 0.111. התוצאות החתומות אינן משתנות.

</div>
