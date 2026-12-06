#!/usr/bin/env python3
"""Compila la guía de estudio y deja el PDF final en guia/Guia_Topologia_General.pdf.

Uso:  python3 guia/compilar_guia.py
Requiere: latexmk y una instalación de TeX Live con los paquetes indicados en README.md.
"""
import shutil
import subprocess
import sys
from pathlib import Path

GUIA = Path(__file__).resolve().parent
FUENTE = "Guia_Topologia_General.tex"
CONSTRUCCION = GUIA / ".construccion"


def main() -> int:
    orden = ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error",
             f"-outdir={CONSTRUCCION.name}", FUENTE]
    resultado = subprocess.run(orden, cwd=GUIA)
    if resultado.returncode != 0:
        print(f"La compilación falló; revise {CONSTRUCCION / 'Guia_Topologia_General.log'}",
              file=sys.stderr)
        return resultado.returncode
    destino = GUIA / "Guia_Topologia_General.pdf"
    shutil.copyfile(CONSTRUCCION / "Guia_Topologia_General.pdf", destino)
    print(f"PDF listo: {destino}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
