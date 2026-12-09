"""Estilo común de las figuras (documentos y video).

Paleta: slots 1-3 de la paleta categórica de referencia (validados en pares):
azul = sumas inferiores, naranja = sumas superiores, aqua = tercer objeto.
"""
import glob
import logging
import os
import warnings

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
logging.getLogger("fontTools").setLevel(logging.ERROR)
warnings.filterwarnings("ignore")

TEXTO = "#191919"
TEXTO2 = "#666666"
REJILLA = "#d0d0d0"
INF = "#257de0"      # sumas inferiores / objeto 1
SUP = "#f47230"      # sumas superiores / objeto 2
AQUA = "#00b894"     # objeto 3
ROJO = "#ec4647"
CURVA = "#191919"
TINTA = "#1f3b8c"    # "tinta azul" de los apuntes

AZULES = LinearSegmentedColormap.from_list(
    "azules", ["#cce3fd", "#84b9f3", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"])
DIVERGENTE = LinearSegmentedColormap.from_list(
    "divergente", ["#1757ac", "#6aabf1", "#efefef", "#f39a9a", "#c42f30"])


# LETRA_MANO=<carpeta con LetraKevin-*.ttf> hace las figuras con la letra manuscrita
LETRA_MANO = os.environ.get("LETRA_MANO")


def _fuentes():
    if not LETRA_MANO:
        return {"font.family": "CMU Serif", "mathtext.fontset": "cm"}
    from matplotlib import font_manager
    for f in glob.glob(os.path.join(LETRA_MANO, "LetraKevin-*.ttf")):
        font_manager.fontManager.addfont(f)
    return {"font.family": "Letra Kevin", "mathtext.fontset": "custom",
            "mathtext.rm": "Letra Kevin", "mathtext.it": "Letra Kevin",
            "mathtext.bf": "Letra Kevin:bold", "mathtext.sf": "Letra Kevin",
            "mathtext.fallback": "cm"}


def aplicar_estilo(base=10):
    plt.rcParams.update({
        **_fuentes(),
        "font.size": base,
        "axes.titlesize": base + 1,
        "axes.labelsize": base,
        "axes.edgecolor": TEXTO2,
        "axes.labelcolor": TEXTO,
        "axes.titlecolor": TEXTO,
        "text.color": TEXTO,
        "xtick.color": TEXTO2,
        "ytick.color": TEXTO2,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.8,
        "lines.linewidth": 2.0,
        "legend.frameon": False,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.03,
        "pdf.fonttype": 42,
        "figure.dpi": 150,
    })


aplicar_estilo()
