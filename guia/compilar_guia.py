#!/usr/bin/env python3
"""Compila la guía de estudio, la hoja de fórmulas y el solucionario del taller de separación (guia/*.pdf).

Uso:  python3 guia/compilar_guia.py
Requiere: latexmk y una instalación de TeX Live con los paquetes indicados en README.md.
"""
import shutil
import subprocess
import sys
from pathlib import Path

GUIA = Path(__file__).resolve().parent
FUENTES = ["Guia_Topologia_General.tex", "Hoja_de_formulas.tex", "Solucionario_Taller_Axiomas_de_separacion.tex"]
CONSTRUCCION = GUIA / ".construccion"


def main() -> int:
    for fuente in FUENTES:
        nombre = Path(fuente).stem
        orden = ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error",
                 f"-outdir={CONSTRUCCION.name}", fuente]
        resultado = subprocess.run(orden, cwd=GUIA)
        if resultado.returncode != 0:
            print(f"La compilación falló; revise {CONSTRUCCION / (nombre + '.log')}", file=sys.stderr)
            return resultado.returncode
        destino = GUIA / f"{nombre}.pdf"
        shutil.copyfile(CONSTRUCCION / f"{nombre}.pdf", destino)
        print(f"PDF listo: {destino}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
