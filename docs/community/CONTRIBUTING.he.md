<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# תרומה למאגר

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · [Italiano](CONTRIBUTING.it.md) · **עברית**

מאגר זה הוא חבילת השחזור של מאמר שפורסם. פניות (issues) מתקבלות בברכה: מספר שאינו תואם, קריאה שהנתונים אינם תומכים בה, סקריפט שנכשל במחשב שלך. נא לציין את הקובץ או את הסעיף במאמר, מה ציפית לקבל ואת הפקודה שהרצת.

## הרצת הבדיקות

```bash
python -m pytest -q
python verify_paper_numbers.py
```

הבדיקות אינן זקוקות לשום מערך נתונים, מלבד תשע בדיקות שמדולגות בלי `data/creditcard.csv` (אפשר להוריד אותו באמצעות `python scripts/get_data.py`). מה אפשר להריץ מחדש ומה אי אפשר מפורט ב-[`REPRODUCIBILITY.md`](../../REPRODUCIBILITY.md).

## בקשות משיכה (Pull requests)

בקשת משיכה המשנה את הסביבה הנעולה (`requirements.txt`, `requirements.lock`) או כל קובץ חתום (אלה שמפורטים ב-`runs/20260704T204343Z/checksums.sha256` וב-`output/v120/SHA256SUMS`) אינה נכנסת לגרסה שפורסמה. היא נכנסת לגרסה חדשה עם ריצה חתומה חדשה, משום שעריכתם תשבור את החותמות ([ADR 0002](../adr/0002-version-1.2.0-is-additive-the-sealed-run-is-never-edited.md)).

שינויים אחרים (תיעוד, בדיקות, קוד תשתית) מתקבלים בברכה. יש להקפיד ש-`python -m pytest -q`, `python verify_paper_numbers.py` ו-`reuse lint` ימשיכו לעבור.

כשמוסיפים קוד חדש, יש להוסיף לו בדיקה לסוויטה האוטומטית (`python -m pytest -q` אוסף 855 בדיקות); שינוי שנוגע רק בתיעוד אינו זקוק לכך.

התרומות מורשות בתנאים המפורטים ב-[`NOTICE`](../../NOTICE): Apache-2.0 לקוד, CC-BY-4.0 לטקסט ולנתונים.

ההשתתפות כפופה ל[קוד ההתנהגות](../../CODE_OF_CONDUCT.md).
