# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README artwork as code: banner, finding cards and results chart in five languages.

Purpose
-------
The script draws, with matplotlib, three SVG pieces for each README language (en, pt-BR, es,
it, he; Hebrew mirrored right to left) in a light and a dark theme, and derives the dark
laboratory lockup PNG from the light one. Every number on the artwork is read from
``paper_numbers.json`` by id (the field ``value_at_generation``), formatted in the shape the
paper prints it (no leading zero, signed differences, decimal comma in pt-BR, es and it), and
the figures that show them are checked against the outputs by ``tests/test_brand.py``. No
number is typed in this file except text labels.

Inputs
------
- ``paper_numbers.json`` (ids listed in ``ART_IDS``)
- ``assets/brand/lab-lockup-light.png`` (the laboratory mark, unchanged)

Outputs
-------
- ``assets/brand/banner-<language>-<light|dark>.svg``
- ``assets/brand/findings-<language>-<light|dark>.svg``
- ``assets/brand/results-<language>-<light|dark>.svg``
- ``assets/brand/lab-lockup-dark.png``
- prints the number of files written

Claim map (no picture without a claim)
--------------------------------------
- ``banner``: the title of the paper in the language of the README and its thesis, with the
  project icon (an F1-versus-threshold curve, the default threshold dashed, the validation
  optimum marked).
- ``findings``, three cards, each with its condition:
  (1) with class reweighting, the threshold moves MLP test F1 from ``mlp.f1_05`` to
  ``mlp.f1_unc`` (``effect.threshold``);
  (2) with class reweighting, the architecture gap is small in F1 (``dF1.primary`` with
  ``dF1.primary_lo`` to ``dF1.primary_hi``) while LR is ahead in AUC-PR
  (``dAUCPR.point`` with ``dAUCPR.lo`` to ``dAUCPR.hi``; ``ms.n_lr_beats_aucpr`` of
  ``seeds.n`` seeds, ``frac.lr_aucpr`` of replicates);
  (3) without reweighting, an additional analysis outside the sealed protocol, the threshold
  stops mattering (``nw.mlp_f1_05``, ``nw.mlp_f1_t``) and the MLP leads in F1 (``nw.dF1``,
  ``nw.dF1_lo``, ``nw.dF1_hi``).
- ``results``: test F1 of each model with class reweighting (``mlp.f1_05``, ``mlp.f1_unc``,
  ``lr.f1_unc``, ``ae.f1``, ``if.f1``) and of the three arms of the additional analysis
  without reweighting, in a separate panel labelled as outside the sealed protocol.
- The threshold-to-architecture ratio is never drawn as one effect: the paper says it is not
  commensurable (about 10 against the edge of the interval, about 80 against the point).
- ``lab-lockup-{light,dark}.png``: the mark of the Codex Hash Research Laboratory. The light
  file is the original, unchanged; the dark one is derived here (stroke colour inverted,
  transparency kept). A mark, not a figure: outside the CC BY 4.0 licence (see ``NOTICE``).

Dependencies
------------
matplotlib 3.11 or newer (it brings the libraqm text layout that Hebrew needs) and Pillow,
which matplotlib installs. Both are already in ``requirements.txt``; nothing is added to
``requirements.lock``, and the artwork is outside the two seals. To install only what the
artwork needs, in a virtual environment outside the repository:
``python3.11 -m venv /tmp/art && /tmp/art/bin/pip install "matplotlib==3.11.0"``.
Text is converted to outlines (``svg.fonttype = path``) and ``svg.hashsalt`` is fixed, so the
SVG files do not depend on an installed font and do not change between runs.

Usage
-----
``python3 -I assets/brand/make_brand.py`` from the repository root.

Status
------
Not part of the sealed run. Artwork derived from the numbers of the paper, version 1.2.0.

Author
------
Carlos Ulisses Flores (Codex Hash Research Laboratory),
ORCID https://orcid.org/0000-0002-6034-7765.
Repository: https://github.com/ulissesflores/operating-point-dominance
"""

import json
import math
import textwrap
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

try:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.ft2font
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle, FancyBboxPatch

    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "svg.fonttype": "path",
            "svg.hashsalt": "operating-point-dominance",
        }
    )
except ImportError:  # the numbers and file names stay usable without the drawing library
    matplotlib = None

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
LANGS = ("en", "pt-BR", "es", "it", "he")
PIECES = ("banner", "findings", "results")
THEMES = {
    "light": {
        "bg": "#F6F8FA",
        "ink": "#0B1B2B",
        "muted": "#57606A",
        "line": "#D0D7DE",
        "card": "#FFFFFF",
        "accent": "#0550AE",
        "accent2": "#0F766E",
        "warn": "#B35900",
    },
    "dark": {
        "bg": "#0D1117",
        "ink": "#E6EDF3",
        "muted": "#9BA7B4",
        "line": "#30363D",
        "card": "#161B22",
        "accent": "#79C0FF",
        "accent2": "#2DD4BF",
        "warn": "#F0883E",
    },
}

# id of paper_numbers.json -> (decimals, explicit plus sign, percent, thousands separator)
ART_IDS = {
    "mlp.f1_05": (3, False, False, False),
    "mlp.f1_unc": (3, False, False, False),
    "effect.threshold": (3, True, False, False),
    "lr.f1_unc": (3, False, False, False),
    "ae.f1": (3, False, False, False),
    "if.f1": (3, False, False, False),
    "dF1.primary": (3, True, False, False),
    "dF1.primary_lo": (3, True, False, False),
    "dF1.primary_hi": (3, True, False, False),
    "dAUCPR.point": (3, True, False, False),
    "dAUCPR.lo": (3, True, False, False),
    "dAUCPR.hi": (3, True, False, False),
    "ms.n_lr_beats_aucpr": (0, False, False, False),
    "seeds.n": (0, False, False, False),
    "frac.lr_aucpr": (1, False, True, False),
    "nw.mlp_f1_05": (3, False, False, False),
    "nw.mlp_f1_t": (3, False, False, False),
    "nw.lr_f1_t": (3, False, False, False),
    "nw.dF1": (3, True, False, False),
    "nw.dF1_lo": (3, True, False, False),
    "nw.dF1_hi": (3, True, False, False),
    "grid.default": (1, False, False, False),
    "split.test": (0, False, False, True),
    "pos.test": (0, False, False, False),
}

_RLM = chr(0x200F)
_LRM = chr(0x200E)  # keeps signs and brackets attached to numbers inside right-to-left text
_MINUS = chr(0x2212)

# Title of the paper in each language (the edition of the README), the thesis in two lines and
# the sealing line. Fields in braces take the numbers of ``numbers()`` already formatted.
TEXTS = {
    "en": {
        "dec": ".",
        "rtl": False,
        "title": (
            "When the threshold matters more than the model: class reweighting and "
            "operating-point dominance in card fraud detection"
        ),
        "thesis": (
            "With class reweighting, the MLP threshold moves F1 more than the MLP-LR switch,",
            "but less than the gap across the four model families.",
        ),
        "seal": (
            "Sealed with SHA-256 · 574 occurrences of paper numbers "
            "compared with their source files"
        ),
        "with": "WITH CLASS REWEIGHTING · SEALED RUN",
        "outside": "ADDITIONAL ANALYSIS · OUTSIDE THE SEALED PROTOCOL",
        "c1_title": ("The threshold moves F1",),
        "c1_rows": ("Threshold {t}", "Validation optimum"),
        "c1_effect": "change in MLP test F1",
        "c1_note": ("MLP, test F1, threshold {t} to the", "validation optimum; class reweighting"),
        "c2_title": ("MLP against LR: small gap in F1,", "LR ahead in AUC-PR"),
        "c2_rows": ("ΔF1, MLP − LR", "ΔAUC-PR, MLP − LR"),
        "c2_note": (
            "Paired 95% interval. LR ahead in AUC-PR",
            "in {n_lr} of {n_seeds} seeds, {frac} of replicates",
        ),
        "c3_title": ("Without reweighting,", "the picture reverses"),
        "c3_delta": "ΔF1, MLP − LR (paired 95% interval)",
        "c3_note": ("MLP test F1; no class reweighting;", "post hoc, sealed separately"),
        "r_with": "Test F1 by model, with class reweighting",
        "r_without": "Test F1, without class reweighting",
        "r_rows": ("MLP, threshold {t}", "MLP, validation optimum", "LR, validation optimum"),
        "r_extra": ("Autoencoder", "Isolation Forest"),
        "r_foot": (
            "Test split: {n_test} transactions, {n_pos} frauds. One "
            "sealed run; the paper gives intervals."
        ),
    },
    "pt-BR": {
        "dec": ",",
        "rtl": False,
        "title": (
            "Quando o limiar importa mais que o modelo: reponderação de classe e dominância "
            "do ponto de operação "
            "na detecção de fraude em cartões"
        ),
        "thesis": (
            "Com reponderação, o limiar do MLP move o F1 mais que a troca entre MLP e LR,",
            "mas menos que a diferença entre as quatro famílias de modelos.",
        ),
        "seal": (
            "Selado com SHA-256 · 574 ocorrências de números do artigo "
            "comparadas com os arquivos de origem"
        ),
        "with": "COM REPONDERAÇÃO DE CLASSES · EXECUÇÃO SELADA",
        "outside": "ANÁLISE ADICIONAL · FORA DO PROTOCOLO SELADO",
        "c1_title": ("O limiar move o F1",),
        "c1_rows": ("Limiar {t}", "Ótimo de validação"),
        "c1_effect": "variação do F1 de teste do MLP",
        "c1_note": ("MLP, F1 de teste, do limiar {t} ao", "ótimo de validação; com reponderação"),
        "c2_title": ("MLP contra LR: diferença pequena no", "F1, LR à frente na AUC-PR"),
        "c2_rows": ("ΔF1, MLP − LR", "ΔAUC-PR, MLP − LR"),
        "c2_note": (
            "Intervalo pareado de 95%. LR à frente na AUC-PR",
            "em {n_lr} de {n_seeds} sementes, {frac} das réplicas",
        ),
        "c3_title": ("Sem reponderação,", "o quadro se inverte"),
        "c3_delta": "ΔF1, MLP − LR (intervalo pareado de 95%)",
        "c3_note": ("F1 de teste do MLP; sem reponderação;", "post hoc, selada à parte"),
        "r_with": "F1 de teste por modelo, com reponderação de classes",
        "r_without": "F1 de teste, sem reponderação de classes",
        "r_rows": ("MLP, limiar {t}", "MLP, ótimo de validação", "LR, ótimo de validação"),
        "r_extra": ("Autoencoder", "Isolation Forest"),
        "r_foot": (
            "Teste: {n_test} transações, {n_pos} fraudes. Uma execução "
            "selada; os intervalos estão no artigo."
        ),
    },
    "es": {
        "dec": ",",
        "rtl": False,
        "title": (
            "Cuando el umbral importa más que el modelo: reponderación de clases y dominancia "
            "del punto de operación en la detección de fraude con tarjetas"
        ),
        "thesis": (
            "Con reponderación, el umbral del MLP mueve el F1 más que el cambio entre MLP y LR,",
            "pero menos que la diferencia entre las cuatro familias.",
        ),
        "seal": (
            "Sellado con SHA-256 · 574 apariciones de números del artículo "
            "comparadas con sus archivos de origen"
        ),
        "with": "CON REPONDERACIÓN DE CLASES · EJECUCIÓN SELLADA",
        "outside": "ANÁLISIS ADICIONAL · FUERA DEL PROTOCOLO SELLADO",
        "c1_title": ("El umbral mueve el F1",),
        "c1_rows": ("Umbral {t}", "Óptimo de validación"),
        "c1_effect": "cambio del F1 de prueba del MLP",
        "c1_note": (
            "MLP, F1 de prueba, del umbral {t} al",
            "óptimo de validación; con reponderación",
        ),
        "c2_title": ("MLP frente a LR: brecha pequeña en", "F1, LR por delante en AUC-PR"),
        "c2_rows": ("ΔF1, MLP − LR", "ΔAUC-PR, MLP − LR"),
        "c2_note": (
            "Intervalo pareado del 95%. LR por delante en AUC-PR",
            "en {n_lr} de {n_seeds} semillas, {frac} de las réplicas",
        ),
        "c3_title": ("Sin reponderación,", "el cuadro se invierte"),
        "c3_delta": "ΔF1, MLP − LR (intervalo pareado del 95%)",
        "c3_note": ("F1 de prueba del MLP; sin reponderación;", "post hoc, sellado aparte"),
        "r_with": "F1 de prueba por modelo, con reponderación de clases",
        "r_without": "F1 de prueba, sin reponderación de clases",
        "r_rows": ("MLP, umbral {t}", "MLP, óptimo de validación", "LR, óptimo de validación"),
        "r_extra": ("Autoencoder", "Isolation Forest"),
        "r_foot": (
            "Prueba: {n_test} transacciones, {n_pos} fraudes. Una ejecución "
            "sellada; los intervalos están en el artículo."
        ),
    },
    "it": {
        "dec": ",",
        "rtl": False,
        "title": (
            "Quando la soglia conta più del modello: ripesatura delle classi e dominanza "
            "del punto operativo nel rilevamento delle frodi con carte di pagamento"
        ),
        "thesis": (
            "Con la ripesatura, la soglia dell'MLP sposta l'F1 più del passaggio tra MLP e LR,",
            "ma meno del divario tra le quattro famiglie di modelli.",
        ),
        "seal": (
            "Sigillato con SHA-256 · 574 occorrenze di numeri dell'articolo "
            "confrontate con i file di origine"
        ),
        "with": "CON RIPESATURA DELLE CLASSI · ESECUZIONE SIGILLATA",
        "outside": "ANALISI AGGIUNTIVA · FUORI DAL PROTOCOLLO SIGILLATO",
        "c1_title": ("La soglia sposta l'F1",),
        "c1_rows": ("Soglia {t}", "Ottimo di validazione"),
        "c1_effect": "variazione dell'F1 di test dell'MLP",
        "c1_note": (
            "MLP, F1 di test, dalla soglia {t}",
            "all'ottimo di validazione; con ripesatura",
        ),
        "c2_title": ("MLP contro LR: divario piccolo", "nell'F1, LR avanti nell'AUC-PR"),
        "c2_rows": ("ΔF1, MLP − LR", "ΔAUC-PR, MLP − LR"),
        "c2_note": (
            "Intervallo accoppiato al 95%. LR avanti nell'AUC-PR",
            "in {n_lr} seed su {n_seeds}, {frac} delle repliche",
        ),
        "c3_title": ("Senza ripesatura,", "il quadro si inverte"),
        "c3_delta": "ΔF1, MLP − LR (intervallo accoppiato al 95%)",
        "c3_note": ("F1 di test dell'MLP; senza ripesatura;", "post hoc, sigillata a parte"),
        "r_with": "F1 di test per modello, con ripesatura delle classi",
        "r_without": "F1 di test, senza ripesatura delle classi",
        "r_rows": ("MLP, soglia {t}", "MLP, ottimo di validazione", "LR, ottimo di validazione"),
        "r_extra": ("Autoencoder", "Isolation Forest"),
        "r_foot": (
            "Test: {n_test} transazioni, {n_pos} frodi. Un'esecuzione "
            "sigillata; gli intervalli sono nell'articolo."
        ),
    },
    "he": {
        "dec": ".",
        "rtl": True,
        "title": (
            "כאשר הסף חשוב יותר מהמודל: שקלול מחדש של המחלקות ודומיננטיות של נקודת הפעולה "
            "בזיהוי הונאות בכרטיסי אשראי"
        ),
        "thesis": (
            "עם שקלול מחדש, הסף של ה־MLP מזיז את ה־F1 יותר מהמעבר בין MLP ל־LR,",
            "אך פחות מהפער בין ארבע משפחות המודלים.",
        ),
        "seal": "חתום ב־SHA-256 · מספרי המאמר: 574 הופעות הושוו לקובצי המקור",
        "with": "עם שקלול מחדש של המחלקות · הרצה חתומה",
        "outside": "ניתוח נוסף · מחוץ לפרוטוקול החתום",
        "c1_title": ("הסף מזיז את ה־F1",),
        "c1_rows": ("סף {t}", "אופטימום האימות"),
        "c1_effect": "שינוי ב־F1 של ה־MLP במבחן",
        "c1_note": ("MLP, F1 במבחן, מסף {t} אל", "אופטימום האימות; עם שקלול מחדש"),
        "c2_title": ("MLP מול LR: פער קטן ב־F1,", "ה־LR מקדים ב־AUC-PR"),
        "c2_rows": ("ΔF1, MLP − LR", "ΔAUC-PR, MLP − LR"),
        "c2_note": (
            "רווח זוגי של 95%. ה־LR מקדים ב־AUC-PR",
            "ב־{n_lr} מתוך {n_seeds} זרעים, {frac} מהחזרות",
        ),
        "c3_title": ("ללא שקלול מחדש,", "התמונה מתהפכת"),
        "c3_delta": "ΔF1, MLP − LR · רווח זוגי של 95%",
        "c3_note": ("F1 של ה־MLP במבחן; בלי שקלול מחדש;", "post hoc, חתום בנפרד"),
        "r_with": "F1 במבחן לפי מודל, עם שקלול מחדש של המחלקות",
        "r_without": "F1 במבחן, ללא שקלול מחדש של המחלקות",
        "r_rows": ("MLP, סף {t}", "MLP, אופטימום האימות", "LR, אופטימום האימות"),
        "r_extra": ("Autoencoder", "Isolation Forest"),
        "r_foot": "מבחן: {n_test} עסקאות, {n_pos} הונאות. הרצה חתומה אחת; הרווחים במאמר.",
    },
}


def expected_files():
    """List every file the script writes, as names relative to ``assets/brand``.

    Returns
    -------
    list of str
        The SVG files (piece, language, theme) and the two lockup PNG files.
    """
    svgs = [f"{p}-{lg}-{th}.svg" for p in PIECES for lg in LANGS for th in THEMES]
    return [*svgs, "lab-lockup-light.png", "lab-lockup-dark.png"]


def load_values():
    """Read the values of ``ART_IDS`` from ``paper_numbers.json``.

    Returns
    -------
    dict
        Maps each id to its ``value_at_generation`` (a number).
    """
    document = json.loads((ROOT / "paper_numbers.json").read_text(encoding="utf-8"))
    by_id = {entry["id"]: entry for entry in document["numbers"]}
    return {i: by_id[i]["value_at_generation"] for i in ART_IDS}


def fmt(value, spec, comma):
    """Format one number the way the paper prints it.

    Round half up on the decimal representation, no leading zero below one, ``+`` for positive
    differences, the minus sign U+2212 for negative ones, and the decimal and thousands
    separators of the language.

    Parameters
    ----------
    value : float
        The value read from ``paper_numbers.json``.
    spec : tuple
        ``(decimals, plus, percent, thousands)`` of ``ART_IDS``.
    comma : bool
        True for the languages that print a decimal comma (pt-BR, es, it).

    Returns
    -------
    str
        For example ``.267``, ``+.545``, ``-.007`` (with U+2212), ``95.6%`` or ``42,722``.
    """
    decimals, plus, percent, thousands = spec
    number = Decimal(repr(round(float(value), 12)))
    if percent:
        number = number.scaleb(2)
    number = number.quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP)
    negative = number < 0
    text = f"{abs(number):f}"
    if thousands:
        text = f"{int(text):,}".replace(",", "." if comma else ",")
    else:
        if abs(number) < 1:
            text = text.replace("0.", ".", 1)
        if comma:
            text = text.replace(".", ",")
    if percent:
        text += "%"
    sign = _MINUS if negative else ("+" if plus else "")
    return sign + text


def numbers(lang):
    """Return every number of the artwork already formatted for one language.

    Parameters
    ----------
    lang : str
        A language code of ``LANGS``.

    Returns
    -------
    dict
        Maps each id of ``ART_IDS`` to the string drawn on the pieces of that language. In
        Hebrew, signs and brackets are protected from reordering by a left-to-right mark.
    """
    comma = TEXTS[lang]["dec"] == ","
    values = load_values()
    out = {i: fmt(values[i], ART_IDS[i], comma) for i in ART_IDS}
    return out


def fields(lang):
    """Build the substitution fields used by the texts of one language.

    Parameters
    ----------
    lang : str
        A language code of ``LANGS``.

    Returns
    -------
    dict
        The formatted numbers under the short names the texts use (``t``, ``n_lr``, ``n_seeds``,
        ``frac``, ``n_test``, ``n_pos``).
    """
    n = numbers(lang)
    mark = _LRM if TEXTS[lang]["rtl"] else ""
    return {
        "t": mark + n["grid.default"] + mark,
        "n_lr": n["ms.n_lr_beats_aucpr"],
        "n_seeds": n["seeds.n"],
        "frac": mark + n["frac.lr_aucpr"] + mark,
        "n_test": n["split.test"],
        "n_pos": n["pos.test"],
    }


def need_drawing():
    """Stop with the install instruction when the drawing library is missing or too old."""
    if matplotlib is None:
        raise SystemExit("matplotlib is required: pip install 'matplotlib==3.11.0'")
    if not hasattr(matplotlib.ft2font, "__libraqm_version__"):
        raise SystemExit("Hebrew needs matplotlib >= 3.11 (libraqm) for the text order")


def box(ax, x, y, w, h, fc, ec="none", lw=0.0, r=6, **kw):
    """Draw a rounded rectangle.

    Parameters
    ----------
    ax : matplotlib.axes.Axes
        Target axes.
    x, y, w, h : float
        Lower left corner, width and height.
    fc, ec : str
        Fill and edge colours.
    lw : float
        Edge width.
    r : float
        Corner radius.
    **kw
        Passed to ``FancyBboxPatch`` (for example ``linestyle``).
    """
    ax.add_patch(
        FancyBboxPatch(
            (x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw, **kw
        )
    )


class Canvas:
    """A figure whose axes cover the whole sheet, in points, drawn left to right or mirrored.

    All layout code goes through ``text``, ``box``, ``line`` and ``dot``: with ``rtl`` true the x
    coordinate is mirrored (``x -> width - x``) and the horizontal alignment flips, so one layout
    serves Hebrew too. Things that must keep their orientation (the icon, number lines) use the
    ``fixed`` argument and absolute coordinates obtained from ``left_of``.

    Parameters
    ----------
    width, height : int
        Size in points (one unit is one point, the same scale as the fonts).
    color : str
        Background colour.
    rtl : bool
        Draw mirrored, right to left.
    """

    def __init__(self, width, height, color, rtl=False):
        """Create the figure and its full-sheet axes (parameters: see the class docstring)."""
        self.fig = plt.figure(figsize=(width / 72, height / 72), facecolor=color)
        self.ax = self.fig.add_axes((0, 0, 1, 1))
        self.ax.set_xlim(0, width)
        self.ax.set_ylim(0, height)
        self.ax.axis("off")
        self.width, self.rtl = width, rtl

    def left_of(self, x, w):
        """Return the absolute left edge of a piece laid out at ``x`` with width ``w``.

        Parameters
        ----------
        x, w : float
            Position and width in the left-to-right layout.

        Returns
        -------
        float
            ``x`` itself, or its mirror image when the canvas is right to left.
        """
        return self.width - x - w if self.rtl else x

    def order(self, i, n):
        """Return the slot of the i-th of ``n`` pieces that must NOT be reversed (icon columns).

        Parameters
        ----------
        i, n : int
            Index and count.

        Returns
        -------
        int
            The slot after the mirror has been undone.
        """
        return n - 1 - i if self.rtl else i

    def box(self, x, y, w, h, *args, **kw):
        """Draw a rounded rectangle, mirrored when right to left (see ``box``)."""
        box(self.ax, self.left_of(x, w), y, w, h, *args, **kw)

    def line(self, x1, y1, x2, y2, color, lw=1.5, style="-", fixed=False):
        """Draw a straight segment.

        Parameters
        ----------
        x1, y1, x2, y2 : float
            End points; absolute when ``fixed`` is true, layout coordinates otherwise.
        color : str
            Line colour.
        lw : float
            Line width in points.
        style : str
            Matplotlib line style.
        fixed : bool
            Skip the mirror.
        """
        if self.rtl and not fixed:
            x1, x2 = self.width - x1, self.width - x2
        self.ax.plot([x1, x2], [y1, y2], color=color, lw=lw, ls=style, solid_capstyle="round")

    def dot(self, x, y, r, color, fixed=False):
        """Draw a filled circle (absolute coordinates when ``fixed``, mirrored otherwise)."""
        if self.rtl and not fixed:
            x = self.width - x
        self.ax.add_patch(Circle((x, y), r, fc=color, ec="none"))

    def text(self, x, y, s, maxw=None, ha="left", fixed=False, **kw):
        """Write ``s`` at (x, y); when wider than ``maxw`` points, shrink the font to fit.

        Parameters
        ----------
        x, y : float
            Anchor point in the left-to-right layout.
        s : str
            Text.
        maxw : float, optional
            Maximum width in points; translations differ in length and must not leave the card.
        ha : str
            ``left``, ``right`` or ``center``, flipped when right to left.
        fixed : bool
            Skip the mirror (absolute coordinates, alignment as given).
        **kw
            Passed to ``Axes.text``.
        """
        if self.rtl and not fixed:
            if any("\u0590" <= ch <= "\u05ff" for ch in s):
                s = _RLM + s  # a Hebrew text that starts in Latin letters still runs right to left
            x, ha = self.width - x, {"left": "right", "right": "left"}.get(ha, ha)
        t = self.ax.text(x, y, s, ha=ha, **kw)
        if maxw:
            r = self.fig.canvas.get_renderer()
            w = t.get_window_extent(r).width * 72 / self.fig.dpi
            if w > maxw:
                t.set_fontsize(t.get_fontsize() * maxw / w * 0.98)
                print(f"  font x{maxw / w * 0.98:.2f}: {s}")

    def save(self, name, color):
        """Write the SVG in ``OUT`` without date or creator metadata and close the figure."""
        self.fig.savefig(OUT / name, facecolor=color, metadata={"Date": None, "Creator": None})
        plt.close(self.fig)


def curve(canvas, x, y, w, h, t, strong):
    """Draw the project mark: F1 against threshold, default threshold dashed, optimum dotted.

    The curve is a mark, not text: it keeps its orientation in the mirrored (Hebrew) layout.

    Parameters
    ----------
    canvas : Canvas
        Target canvas.
    x, y, w, h : float
        Box in the left-to-right layout (lower left corner and size).
    t : dict
        Theme colours.
    strong : bool
        True for the icon (full colours), False for the large faded decoration.
    """
    x0 = canvas.left_of(x, w)
    pts = []
    for k in range(61):
        u = k / 60
        v = 1 / (1 + math.exp(-16 * (u - 0.55))) * (1 - 0.35 * u**8)
        pts.append((x0 + u * w, y + 0.06 * h + 0.84 * h * v))
    colour = t["accent"] if strong else t["line"]
    for (xa, ya), (xb, yb) in zip(pts, pts[1:], strict=False):
        canvas.line(xa, ya, xb, yb, colour, 3.0 if strong else 9.0, fixed=True)
    cut = x0 + 0.2 * w  # default threshold: low F1
    canvas.line(cut, y, cut, y + h, t["warn"], 1.6 if strong else 2.4, "--", fixed=True)
    best = max(pts, key=lambda p: p[1])
    canvas.dot(best[0], best[1], h * (0.07 if strong else 0.05), t["accent2"], fixed=True)


def icon(canvas, x, y, s, t):
    """Draw the project icon: a rounded square holding the threshold curve.

    Parameters
    ----------
    canvas : Canvas
        Target canvas.
    x, y : float
        Lower left corner.
    s : float
        Side of the square.
    t : dict
        Theme colours.
    """
    canvas.box(x, y, s, s, t["card"], t["line"], 1.5, r=s * 0.18)
    curve(canvas, x + s * 0.16, y + s * 0.2, s * 0.68, s * 0.6, t, True)


def split_title(lang):
    """Split the paper title at its colon into a main title and a subtitle.

    Parameters
    ----------
    lang : str
        A language code of ``LANGS``.

    Returns
    -------
    tuple of str
        ``(main, subtitle)``; the subtitle is empty when the title has no colon.
    """
    main, _, sub = TEXTS[lang]["title"].partition(": ")
    return main, sub


def banner(lang, theme, t):
    """Draw the banner: icon, title of the paper in the language, thesis and sealing line.

    Parameters
    ----------
    lang : str
        A language code of ``LANGS``.
    theme : str
        Theme name (goes in the file name).
    t : dict
        Theme colours.
    """
    L = TEXTS[lang]
    c = Canvas(1280, 300, t["bg"], L["rtl"])
    curve(c, 1000, 20, 240, 250, t, False)
    icon(c, 64, 86, 128, t)
    main, sub = split_title(lang)
    c.text(232, 214, main, 740, color=t["ink"], fontsize=34, fontweight="bold")
    for k, line in enumerate(textwrap.wrap(sub, 78)):
        c.text(232, 178 - 24 * k, line, 740, color=t["ink"], fontsize=17)
    for k, line in enumerate(L["thesis"]):
        c.text(232, 112 - 24 * k, line, 740, color=t["accent"], fontsize=16)
    c.text(232, 48, L["seal"], 740, color=t["muted"], fontsize=13)
    c.save(f"banner-{lang}-{theme}.svg", t["bg"])


def card(c, x, y, t, label, titles, outside=False):
    """Draw the frame of one finding card (393 x 410) with its condition label and title.

    Parameters
    ----------
    c : Canvas
        Target canvas.
    x, y : float
        Lower left corner.
    t : dict
        Theme colours.
    label : str
        The condition, in small capitals (sealed run or additional analysis).
    titles : tuple of str
        One or two lines of the card title.
    outside : bool
        True for the card outside the sealed protocol (label in the warning colour).
    """
    c.box(x, y, 393, 410, t["card"], t["warn"] if outside else t["line"], 1.4, r=14)
    c.text(
        x + 24,
        y + 372,
        label,
        345,
        color=t["warn"] if outside else t["accent"],
        fontsize=11,
        fontweight="bold",
    )
    for k, line in enumerate(titles):
        c.text(x + 24, y + 340 - 27 * k, line, 345, color=t["ink"], fontsize=18, fontweight="bold")


def bars(c, x, y, t, rows, values, colors):
    """Draw labelled horizontal bars on a 0 to 1 scale, with the value after each bar.

    Parameters
    ----------
    c : Canvas
        Target canvas.
    x, y : float
        Lower left corner of the first row.
    t : dict
        Theme colours.
    rows : tuple of str
        Row labels.
    values : tuple of float
        Bar values between 0 and 1.
    colors : tuple of str
        Bar colours.
    """
    for i, (label, v, color) in enumerate(zip(rows, values, colors, strict=True)):
        yy = y - i * 66
        c.text(x, yy + 30, label, 345, color=t["ink"], fontsize=14)
        c.box(x, yy, 250, 22, t["line"], r=5)
        c.box(x, yy, 250 * v, 22, color, r=5)
        yield yy, 250


def findings(lang, theme, t):
    """Draw the three finding cards of one language and theme.

    Parameters
    ----------
    lang : str
        A language code of ``LANGS``.
    theme : str
        Theme name (goes in the file name).
    t : dict
        Theme colours.
    """
    L, n, f, v = TEXTS[lang], numbers(lang), fields(lang), load_values()
    c = Canvas(1280, 450, t["bg"], L["rtl"])
    # card 1: the threshold moves F1 (with class reweighting)
    x, y = 30, 20
    card(c, x, y, t, L["with"], L["c1_title"])
    rows = tuple(s.format(**f) for s in L["c1_rows"])
    shown = (n["mlp.f1_05"], n["mlp.f1_unc"])
    for (yy, wbar), s in zip(
        bars(
            c,
            x + 24,
            y + 248,
            t,
            rows,
            (v["mlp.f1_05"], v["mlp.f1_unc"]),
            (t["muted"], t["accent"]),
        ),
        shown,
        strict=True,
    ):
        c.text(x + 24 + wbar + 10, yy + 3, s, color=t["ink"], fontsize=17, fontweight="bold")
    c.text(
        x + 24, y + 128, n["effect.threshold"], color=t["accent2"], fontsize=38, fontweight="bold"
    )
    c.text(x + 24, y + 102, L["c1_effect"], 345, color=t["muted"], fontsize=13)
    for k, line in enumerate(L["c1_note"]):
        c.text(x + 24, y + 62 - 20 * k, line.format(**f), 345, color=t["muted"], fontsize=12)
    # card 2: the architecture gap (with class reweighting); a number line keeps its orientation
    x = 443
    card(c, x, y, t, L["with"], L["c2_title"])
    lo, hi, span = -0.12, 0.06, 320
    x0 = c.left_of(x + 24, span + 8) + 4
    scale = span / (hi - lo)
    zero = x0 + (0 - lo) * scale
    series = (
        ("dF1.primary", "dF1.primary_lo", "dF1.primary_hi", y + 244, t["accent"]),
        ("dAUCPR.point", "dAUCPR.lo", "dAUCPR.hi", y + 164, t["warn"]),
    )
    for label, (pid, lid, hid, yy, color) in zip(L["c2_rows"], series, strict=True):
        mark = _LRM if L["rtl"] else ""
        interval = f"{mark}{n[pid]} [{n[lid]}, {n[hid]}]{mark}"
        c.text(x + 24, yy + 26, label, 160, color=t["ink"], fontsize=13)
        c.text(
            x + 369,
            yy + 26,
            interval,
            175,
            ha="right",
            color=t["ink"],
            fontsize=13,
            fontweight="bold",
        )
        c.line(zero, yy - 12, zero, yy + 12, t["muted"], 1.2, "--", fixed=True)
        c.line(x0 + (v[lid] - lo) * scale, yy, x0 + (v[hid] - lo) * scale, yy, color, 5, fixed=True)
        c.dot(x0 + (v[pid] - lo) * scale, yy, 7, color, fixed=True)
    c.text(zero, y + 134, "0", color=t["muted"], fontsize=12, ha="center", fixed=True)
    for k, line in enumerate(L["c2_note"]):
        c.text(x + 24, y + 62 - 20 * k, line.format(**f), 345, color=t["muted"], fontsize=12)
    # card 3: without reweighting, outside the sealed protocol
    x = 856
    card(c, x, y, t, L["outside"], L["c3_title"], outside=True)
    rows = tuple(s.format(**f) for s in L["c1_rows"])
    shown = (n["nw.mlp_f1_05"], n["nw.mlp_f1_t"])
    for (yy, wbar), s in zip(
        bars(
            c,
            x + 24,
            y + 248,
            t,
            rows,
            (v["nw.mlp_f1_05"], v["nw.mlp_f1_t"]),
            (t["muted"], t["warn"]),
        ),
        shown,
        strict=True,
    ):
        c.text(x + 24 + wbar + 10, yy + 3, s, color=t["ink"], fontsize=17, fontweight="bold")
    c.text(x + 24, y + 128, L["c3_delta"], 345, color=t["muted"], fontsize=13)
    mark = _LRM if L["rtl"] else ""
    delta = f"{mark}{n['nw.dF1']} [{n['nw.dF1_lo']}, {n['nw.dF1_hi']}]{mark}"
    c.text(x + 24, y + 96, delta, 345, color=t["accent2"], fontsize=21, fontweight="bold")
    for k, line in enumerate(L["c3_note"]):
        c.text(x + 24, y + 62 - 20 * k, line, 345, color=t["muted"], fontsize=12)
    c.save(f"findings-{lang}-{theme}.svg", t["bg"])


def results(lang, theme, t):
    """Draw the results chart: test F1 by model, with and without reweighting, in two panels.

    Parameters
    ----------
    lang : str
        A language code of ``LANGS``.
    theme : str
        Theme name (goes in the file name).
    t : dict
        Theme colours.
    """
    L, n, f, v = TEXTS[lang], numbers(lang), fields(lang), load_values()
    c = Canvas(1280, 440, t["bg"], L["rtl"])
    # left panel: with class reweighting (sealed run), five models
    x, y = 30, 60
    c.box(x, y, 700, 350, t["card"], t["line"], 1.4, r=14)
    c.text(x + 28, y + 314, L["with"], 640, color=t["accent"], fontsize=12, fontweight="bold")
    c.text(x + 28, y + 282, L["r_with"], 640, color=t["ink"], fontsize=19, fontweight="bold")
    labels = (*(s.format(**f) for s in L["r_rows"][:3]), *L["r_extra"])
    ids = ("mlp.f1_05", "mlp.f1_unc", "lr.f1_unc", "ae.f1", "if.f1")
    colors = (t["muted"], t["accent"], t["accent"], t["muted"], t["muted"])
    for i, (label, i_d, color) in enumerate(zip(labels, ids, colors, strict=True)):
        yy = y + 232 - i * 46
        c.text(x + 28, yy + 4, label, 250, color=t["ink"], fontsize=14)
        c.box(x + 290, yy, 300, 22, t["line"], r=5)
        c.box(x + 290, yy, 300 * v[i_d], 22, color, r=5)
        c.text(
            x + 290 + 300 + 10,
            yy + 3,
            n[i_d],
            color=t["ink"],
            fontsize=16,
            fontweight="bold",
        )
    # right panel: without class reweighting (additional analysis), three arms
    x = 750
    c.box(x, y, 500, 350, t["card"], t["warn"], 1.4, r=14)
    c.text(x + 28, y + 314, L["outside"], 444, color=t["warn"], fontsize=12, fontweight="bold")
    c.text(x + 28, y + 282, L["r_without"], 444, color=t["ink"], fontsize=19, fontweight="bold")
    labels = tuple(s.format(**f) for s in L["r_rows"])
    ids = ("nw.mlp_f1_05", "nw.mlp_f1_t", "nw.lr_f1_t")
    colors = (t["muted"], t["warn"], t["warn"])
    for i, (label, i_d, color) in enumerate(zip(labels, ids, colors, strict=True)):
        yy = y + 232 - i * 46
        c.text(x + 28, yy + 4, label, 190, color=t["ink"], fontsize=14)
        c.box(x + 230, yy, 190, 22, t["line"], r=5)
        c.box(x + 230, yy, 190 * v[i_d], 22, color, r=5)
        c.text(
            x + 230 + 190 + 10,
            yy + 3,
            n[i_d],
            color=t["ink"],
            fontsize=16,
            fontweight="bold",
        )
    mark = _LRM if L["rtl"] else ""
    delta = f"{mark}{n['nw.dF1']} [{n['nw.dF1_lo']}, {n['nw.dF1_hi']}]{mark}"
    c.text(x + 28, y + 84, L["c3_delta"], 444, color=t["muted"], fontsize=13)
    c.text(x + 28, y + 52, delta, 444, color=t["accent2"], fontsize=21, fontweight="bold")
    c.text(30, 30, L["r_foot"].format(**f), 1220, color=t["muted"], fontsize=13)
    c.save(f"results-{lang}-{theme}.svg", t["bg"])


def dark_mark():
    """Derive ``lab-lockup-dark.png`` from the original light mark: black stroke -> theme ink."""
    from PIL import Image  # installed with matplotlib

    light = Image.open(OUT / "lab-lockup-light.png").convert("RGBA")
    r, g, b = (int(THEMES["dark"]["ink"][i : i + 2], 16) for i in (1, 3, 5))
    dark = Image.new("RGBA", light.size, (r, g, b, 0))
    dark.putalpha(light.getchannel("A"))
    dark.save(OUT / "lab-lockup-dark.png", optimize=True)


def main():
    """Draw banner, findings and results in every language and theme, and the dark mark."""
    need_drawing()
    for lang in LANGS:
        for theme, t in THEMES.items():
            banner(lang, theme, t)
            findings(lang, theme, t)
            results(lang, theme, t)
    dark_mark()
    shown = OUT.relative_to(ROOT) if OUT.is_relative_to(ROOT) else OUT
    print(f"{len(expected_files())} files -> {shown}")


if __name__ == "__main__":
    main()
