# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Generate the Spanish and Italian figures for the es and it editions of the paper.

Purpose
-------
``scripts/make_figures.py`` is sealed by ``runs/20260704T204343Z/checksums.sha256`` and writes
Portuguese labels. ``scripts/make_figures_en.py`` already wraps the matplotlib text entry points
so that every label passes through a translation function on its way in. This script reuses that
wrapper unchanged and only swaps the translation table: the four editions are rendered by the same
plotting code from the same sealed inputs. Spanish and Italian share the Portuguese number format
(thousands dot), so thousands pass through untouched; the decimals the sealed module formats with a
point (``F1=0.267``) get the comma of the edition, intervals get ``;`` as separator, and axis ticks
follow the locale of the language (``es_ES.UTF-8`` or ``it_IT.UTF-8``, which must be installed).

Inputs
------
``output/results.json`` and ``output/scores_test.npz`` (sealed, read only).

Outputs
-------
``output/figures-<lang>/*`` (PDF, PNG and SVG) for ``<lang>`` in ``es`` and ``it``. These are not
sealed paths. After running, ``shasum -a 256 -c runs/20260704T204343Z/checksums.sha256`` must
still report no failure.

How to run
----------
``python scripts/make_figures_i18n.py es`` (or ``it``) from the repository root.

Status
------
Added in version 1.2.0; produces the figures of the Spanish and Italian editions.

Author
------
Carlos Ulisses Flores (Codex Hash Ltda.), ORCID 0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/operating-point-dominance
"""

from __future__ import annotations

import argparse
import locale
import re
import sys
from pathlib import Path

import matplotlib

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_figures_en as mfe  # noqa: E402  (installs the Axes wrappers on import)

# Keys are the Portuguese strings of the sealed module (the same keys as the English table).
GLOSSARIES: dict[str, dict[str, str]] = {
    "es": {
        "ΔF1 = F1(MLP) − F1(LR), bootstrap pareado do teste": (
            "ΔF1 = F1(MLP) − F1(LR), bootstrap pareado en prueba"
        ),
        "queda média de F1 ao permutar (validação)": "caída media de F1 al permutar (validación)",
        "prevalência π (ponto de operação fixo)": "prevalencia π (punto de operación fijo)",
        "validação (grade 0,01–0,99)": "validación (malla 0,01–0,99)",
        "teste (grade 0,01–0,99)": "prueba (malla 0,01–0,99)",
        "teto da grade 0,99": "techo de la malla 0,99",
        "MLP teste @0,50 (default)": "MLP prueba @0,50 (default)",
        "MLP teste @": "MLP prueba @",
        "contagem (escala log)": "recuento (escala log)",
        "F1 (classe positiva)": "F1 (clase positiva)",
        "limiar de decisão": "umbral de decisión",
        "legítimas (0)": "legítimas (0)",
        "fraudes (1)": "fraudes (1)",
        " sem censura ": " sin censura ",
        " (analítico)": " (analítico)",
        "default 0,5": "default 0,5",
        "prev. ": "pred. ",
        "real ": "real ",
        "IC 95%": "IC del 95%",
        "frequência": "frecuencia",
        "Precisão": "Precisión",
        "Recall": "Revocación",
    },
    "it": {
        "ΔF1 = F1(MLP) − F1(LR), bootstrap pareado do teste": (
            "ΔF1 = F1(MLP) − F1(LR), bootstrap appaiato sul test"
        ),
        "queda média de F1 ao permutar (validação)": "calo medio di F1 permutando (validazione)",
        "prevalência π (ponto de operação fixo)": "prevalenza π (punto operativo fisso)",
        "validação (grade 0,01–0,99)": "validazione (griglia 0,01–0,99)",
        "teste (grade 0,01–0,99)": "test (griglia 0,01–0,99)",
        "teto da grade 0,99": "tetto della griglia 0,99",
        "MLP teste @0,50 (default)": "MLP test @0,50 (default)",
        "MLP teste @": "MLP test @",
        "contagem (escala log)": "conteggio (scala log)",
        "F1 (classe positiva)": "F1 (classe positiva)",
        "limiar de decisão": "soglia di decisione",
        "legítimas (0)": "legittime (0)",
        "fraudes (1)": "frodi (1)",
        " sem censura ": " non censurato ",
        " (analítico)": " (analitico)",
        "default 0,5": "default 0,5",
        "prev. ": "pred. ",
        "real ": "reale ",
        "IC 95%": "IC al 95%",
        "frequência": "frequenza",
        "Precisão": "Precisione",
    },
}
LOCALES = {"es": "es_ES.UTF-8", "it": "it_IT.UTF-8"}
# Only "0.xxx" (every F1, AUC-PR and tau in the sealed module lies in [0, 1]); "284.807" is a
# thousands group in the Portuguese source and must stay as it is.
_DECIMAL = re.compile(r"(?<![\w.])(-?0)\.(\d+)")
_INTERVAL = re.compile(r"\[(-?0,\d+), (-?0,\d+)\]")


def translator(lang: str):
    """Build the translation function for one language.

    Parameters
    ----------
    lang : str
        ``"es"`` or ``"it"``.

    Returns
    -------
    callable
        Maps a string, or a list or tuple of strings, to its translated form with decimal commas;
        other values pass through. One regex pass with the longest keys first, so a composite label
        wins over its fragments and translated text is never translated again (the noun *default*
        stays as in the Portuguese figures and in the text of every edition).
    """
    table = GLOSSARIES[lang]
    keys = re.compile("|".join(re.escape(k) for k in sorted(table, key=len, reverse=True)))

    def translate(value):
        """Translate one matplotlib text argument (see :func:`translator`)."""
        if isinstance(value, str):
            value = keys.sub(lambda m: table[m.group(0)], value)
            return _INTERVAL.sub(r"[\1; \2]", _DECIMAL.sub(r"\1,\2", value))
        if isinstance(value, (list, tuple)) and any(isinstance(v, str) for v in value):
            return type(value)(translate(v) for v in value)
        return value

    return translate


def install(lang: str) -> None:
    """Switch every matplotlib text entry point and the axis ticks to one language.

    Parameters
    ----------
    lang : str
        ``"es"`` or ``"it"``.
    """
    # The wrappers installed by make_figures_en look up the module-level name `translate` at
    # call time, so rebinding it here is enough to switch the language.
    mfe.translate = translator(lang)
    locale.setlocale(locale.LC_NUMERIC, LOCALES[lang])
    matplotlib.rcParams["axes.formatter.use_locale"] = True


def main() -> None:
    """Render every figure of the sealed module into ``output/figures-<lang>/``."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("lang", choices=sorted(GLOSSARIES))
    lang = ap.parse_args().lang
    install(lang)
    mfe.mf.FIG = mfe.mf.ROOT / "output" / f"figures-{lang}"
    mfe.mf.main()
    print(f"[OK] {lang} figures -> {mfe.mf.FIG.relative_to(mfe.mf.ROOT).as_posix()}")


if __name__ == "__main__":
    main()
