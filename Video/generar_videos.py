#!/usr/bin/env python3
"""Genera los videos narrados de la guía de topología.

Cada capítulo es un archivo beamer ``fuente/capNN.tex``. La narración se escribe
dentro del propio .tex, en líneas de comentario que empiezan por ``%@``:

    \\begin{frame}{Título}
    %@ Texto que se lee mientras se ve la primera página del marco.
    contenido...
    \\pause
    %@ Texto que se lee al aparecer el paso siguiente.
    más contenido...
    \\end{frame}

Dentro de un marco, cada línea que sea solo ``\\pause`` o ``%@@`` separa una
página (overlay) de la siguiente. El script comprueba que el número de bloques
de narración coincide con el número de páginas que beamer produjo para cada
marco (lo lee de las etiquetas de página del PDF) y aborta si no coinciden.

Flujo por capítulo:
  1. latexmk (pdflatex) -> PDF de diapositivas.
  2. pdftoppm -> una imagen PNG de 1920x1080 por página.
  3. pico2wave (voz es-ES) -> un WAV por página; sox añade silencios y concatena.
  4. ffmpeg -> MP4 (H.264 + AAC) con subtítulos incrustados (pista desactivable),
     marcas de capítulo por diapositiva, más un .srt y un guion .md aparte.

Uso:
  python3 Video/generar_videos.py            # todos los capítulos
  python3 Video/generar_videos.py cap03      # solo algunos (también repaso1, ...)
  python3 Video/generar_videos.py --solo-pdf # compila y verifica, sin audio ni video

Requisitos (Ubuntu): texlive (latex-extra, fonts-extra, lang-spanish, pictures,
science, plain-generic), latexmk, poppler-utils, libttspico-utils, sox, ffmpeg y
el paquete de Python pypdf.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import shutil
import subprocess
import sys
import wave
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

from pypdf import PdfReader

RAIZ = Path(__file__).resolve().parent
FUENTE = RAIZ / "fuente"
OBRA = RAIZ / ".construccion"          # temporal, fuera de git
GUIONES = RAIZ / "guiones"
SUBTITULOS = RAIZ / "subtitulos"

ANCHO, ALTO, FPS = 1920, 1080, 12
VELOCIDAD_VOZ = 92                     # porcentaje de la velocidad normal de Pico
SILENCIO_ANTES, SILENCIO_DESPUES = 0.35, 0.75
DURACION_SIN_NARRACION = 3.0

# Ajustes de pronunciación SOLO para la síntesis de voz (los subtítulos y el
# guion conservan la grafía correcta). Pico lee con reglas del español.
PRONUNCIACION = [
    (r"\bHausdorff\b", "Jáusdorf"),
    (r"\bWeierstrass\b", "Váierstras"),
    (r"\bCauchy\b", "Coshí"),
    (r"\bRiemann\b", "Ríman"),
    (r"\bFréchet\b", "Freshé"),
    (r"\bEuler\b", "Óiler"),
    (r"\bKönigsberg\b", "Kénigsberg"),
    (r"\bBendixson\b", "Béndikson"),
    (r"\bUrysohn\b", "Urisón"),
    (r"\bTietze\b", "Títse"),
    (r"\bSorgenfrey\b", "Sórguenfrai"),
    (r"\bKuratowski\b", "Kuratofski"),
    (r"\bSierpiński\b", "Sierpiñski"),
    (r"\bHeine\b", "Jáine"),
    (r"\bBorel\b", "Borél"),
    (r"\bDedekind\b", "Dédekind"),
    (r"\bBrouwer\b", "Bráuer"),
    (r"\bLindelöf\b", "Líndelof"),
    (r"\bTychonoff\b", "Tíjonof"),
    (r"\bPoincaré\b", "Puancaré"),
    (r"\bMöbius\b", "Mébius"),
    (r"\bKlein\b", "Kláin"),
    (r"\bSchröder\b", "Shréder"),
    (r"\bBernstein\b", "Bérnstain"),
    (r"\bAlexandroff\b", "Alexándrof"),
    (r"\bLebesgue\b", "Lebég"),
    (r"\bHardy\b", "Járdi"),
    (r"\bJones\b", "Yóns"),
    (r"\bMunkres\b", "Mánkres"),
    (r"\bHierholzer\b", "Jírjolser"),
    (r"\bListing\b", "Lísting"),
    (r"\bClebsch\b", "Klebsh"),
    (r"\bGauss\b", "Gaus"),
    (r"\bGöttingen\b|\bGotinga\b", "Gotinga"),
    (r"\bLüroth\b", "Lúrot"),
    (r"\bKronecker\b", "Kronéker"),
    (r"\bKummer\b", "Kúmer"),
    (r"\bMysior\b", "Mísior"),
    (r"\bZorn\b", "Sorn"),
    (r"\bNiemytzki\b", "Niemitski"),
    (r"\bSchoenflies\b", "Shénflis"),
    (r"\bGouvêa\b", "Guvéa"),
    (r"\bDauben\b", "Dáuben"),
    (r"\bThomae\b", "Tómae"),
    (r"\bHilbert\b", "Jílbert"),
    (r"\bJordan\b", "Yordán"),
    (r"\bBaire\b", "Ber"),
    (r"\bPeano\b", "Peano"),
    (r"\bHeine–Borel\b", "Jáine Borél"),
    (r"\bLipschutz\b", "Lípshuts"),
    (r"\bGentzen\b", "Guéntsen"),
    (r"\bKneiphof\b", "Knáipjof"),
    (r"\bPregel\b", "Préguel"),
    (r"\bSteen\b", "Stin"),
    (r"\bSeebach\b", "Síbaj"),
    (r"\bWillard\b", "Uílard"),
    (r"\bDugundji\b", "Dugúndyi"),
    (r"\bTrennungsaxiom\b", "Trénungs-axiom"),
    (r"\bVarela Achurra\b", "Varela Achurra"),
    (r"\bFACINET\b", "Fasinet"),
    (r"–", ", "),
    (r"—", ", "),
    (r"«|»|“|”", ""),
]


@dataclass
class Marco:
    numero: int
    titulo: str
    segmentos: list[str] = field(default_factory=list)


@dataclass
class Pagina:
    indice: int            # 0-based en el PDF
    marco: Marco
    texto: str
    wav: Path | None = None
    duracion: float = 0.0


def ejecutar(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    res = subprocess.run(cmd, capture_output=True, text=True, errors="replace", **kw)
    if res.returncode != 0:
        sys.stderr.write(res.stdout[-4000:] + res.stderr[-4000:])
        raise SystemExit(f"Falló: {' '.join(cmd[:4])} ...")
    return res


def metadatos(tex: str) -> tuple[str, str]:
    archivo = re.search(r"^%\s*ARCHIVO:\s*(\S+)", tex, re.M)
    titulo = re.search(r"^%\s*TITULO:\s*(.+)$", tex, re.M)
    if not archivo or not titulo:
        raise SystemExit("Falta la cabecera '% ARCHIVO:' o '% TITULO:'")
    return archivo.group(1).strip(), titulo.group(1).strip()


SIMBOLOS_TITULO = {
    "vacio": "∅", "varnothing": "∅", "emptyset": "∅", "tau": "τ", "sigma": "σ", "eps": "ε",
    "varepsilon": "ε", "delta": "δ", "Pa": "𝒫", "N": "ℕ", "Z": "ℤ", "Q": "ℚ", "R": "ℝ", "C": "ℂ",
    "RK": "ℝ_K", "Rl": "ℝ_ℓ", "infty": "∞", "times": "×", "cap": " ∩ ", "cup": " ∪ ",
    "setminus": " ∖ ", "Rightarrow": " ⇒ ", "iff": " ⇔ ", "to": " → ", "cong": " ≅ ",
    "colon": ": ", "notin": " ∉ ", "subseteq": " ⊆ ", "in": " ∈ ", "neq": " ≠ ", "le": " ≤ ", "ge": " ≥ ",
}
_SUB = dict(zip("0123456789aeoxhklmnpstijruv+-", "₀₁₂₃₄₅₆₇₈₉ₐₑₒₓₕₖₗₘₙₚₛₜᵢⱼᵣᵤᵥ₊₋"))
_SUP = dict(zip("0123456789ni+-", "⁰¹²³⁴⁵⁶⁷⁸⁹ⁿⁱ⁺⁻"))


def _leer_argumento(s: str, i: int) -> tuple[str, int]:
    """Lee un argumento TeX desde s[i]: un grupo {...}, una macro o un carácter."""
    while i < len(s) and s[i] == " ":
        i += 1
    if i >= len(s):
        return "", i
    if s[i] == "{":
        profundidad = 0
        for j in range(i, len(s)):
            if s[j] == "{" and s[j - 1] != "\\":
                profundidad += 1
            elif s[j] == "}" and s[j - 1] != "\\":
                profundidad -= 1
                if profundidad == 0:
                    return s[i + 1:j], j + 1
        return s[i + 1:], len(s)
    m = re.match(r"\\[a-zA-Z]+|\\.", s[i:])
    if m:
        return m.group(0), i + len(m.group(0))
    return s[i], i + 1


def _titulo_unicode(s: str) -> str:
    out: list[str] = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            siguiente = s[i + 1:i + 2]
            if siguiente in ("{", "}"):
                out.append(siguiente)
                i += 2
                continue
            if siguiente in (",", ";", " ", "!"):
                out.append(" ")
                i += 2
                continue
            if siguiente == "_":
                out.append("_")
                i += 2
                continue
            m = re.match(r"\\([a-zA-Z]+) *", s[i:])
            if not m:
                i += 1
                continue
            nombre = m.group(1)
            i += len(m.group(0))
            if nombre == "texorpdfstring":
                a, i = _leer_argumento(s, i)
                _, i = _leer_argumento(s, i)
                out.append(_titulo_unicode(a))
            elif nombre == "card":
                a, i = _leer_argumento(s, i)
                out.append("|" + _titulo_unicode(a) + "|")
            elif nombre == "frac":
                a, i = _leer_argumento(s, i)
                b, i = _leer_argumento(s, i)
                out.append(_titulo_unicode(a) + "/" + _titulo_unicode(b))
            elif nombre == "sqrt":
                a, i = _leer_argumento(s, i)
                out.append("√" + _titulo_unicode(a))
            elif nombre in ("textbf", "textit", "emph", "text", "mathrm", "mathbb", "mathcal", "mathbf"):
                a, i = _leer_argumento(s, i)
                out.append(_titulo_unicode(a))
            elif nombre == "not":
                # Negación: \not\Rightarrow -> ⇏, \not\in -> ∉, \not\subseteq -> ⊈; si no, U+0338.
                m2 = re.match(r"\\([a-zA-Z]+) *", s[i:])
                negados = {"Rightarrow": " ⇏ ", "in": " ∉ ", "subseteq": " ⊈ ", "cong": " ≇ ", "le": " ≰ "}
                if m2 and m2.group(1) in negados:
                    out.append(negados[m2.group(1)])
                    i += len(m2.group(0))
                else:
                    out.append("\u0338")
            else:
                out.append(SIMBOLOS_TITULO.get(nombre, ""))
        elif c in "_^":
            a, i = _leer_argumento(s, i + 1)
            a = _titulo_unicode(a)
            tabla = _SUB if c == "_" else _SUP
            if a and all(ch in tabla for ch in a):
                out.append("".join(tabla[ch] for ch in a))
            else:
                out.append(c + (a if len(a) == 1 else "(" + a + ")"))
        elif c in "{}$":
            i += 1
        elif c == "~":
            out.append(" ")
            i += 1
        else:
            out.append(c)
            i += 1
    return "".join(out)


def limpiar_titulo(t: str) -> str:
    """Título de marco en texto plano con símbolos Unicode (guion y capítulos del MP4)."""
    t = _titulo_unicode(t).replace("---", "—").replace("--", "–")
    return re.sub(r"\s+", " ", t).strip()


def analizar_marcos(tex: str) -> list[Marco]:
    """Divide el .tex en marcos y cada marco en segmentos de narración."""
    marcos: list[Marco] = []
    patron = re.compile(r"\\begin\{frame\}(.*?)\\end\{frame\}", re.S)
    # La portada (\portada) es un marco que no aparece literalmente: se marca
    # con un comentario %@portada seguido de sus líneas %@.
    cuerpo = tex.split("\\begin{document}", 1)[1]
    fichas = []
    for m in re.finditer(r"(%@portada.*?)(?=\\begin\{frame\}|\\portada|\\end\{document\})|"
                         r"\\begin\{frame\}(.*?)\\end\{frame\}", cuerpo, re.S):
        fichas.append(m)
    n = 0
    for m in fichas:
        n += 1
        if m.group(1) is not None:
            bloque, titulo = m.group(1), "Portada"
        else:
            bloque = m.group(2)
            t = re.match(r"\s*(?:\[[^\]]*\])?\s*\{(.*?)\}\s*$", bloque.split("\n", 1)[0])
            titulo = limpiar_titulo(t.group(1)) if t else "(sin título)"
        segs: list[list[str]] = [[]]
        for linea in bloque.split("\n"):
            s = linea.strip()
            if s == "\\pause" or s.startswith("%@@"):
                segs.append([])
            elif s.startswith("%@") and not s.startswith("%@portada"):
                segs[-1].append(s[2:].strip())
        marcos.append(Marco(n, titulo, [" ".join(x).strip() for x in segs]))
    del patron
    return marcos


def compilar(tex_path: Path, destino: Path) -> Path:
    destino.mkdir(parents=True, exist_ok=True)
    ejecutar(["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error",
              f"-outdir={destino}", tex_path.name], cwd=FUENTE)
    return destino / (tex_path.stem + ".pdf")


def emparejar(pdf: Path, marcos: list[Marco]) -> list[Pagina]:
    lector = PdfReader(str(pdf))
    etiquetas = list(lector.page_labels)
    conteo: dict[int, list[int]] = {}
    for i, e in enumerate(etiquetas):
        conteo.setdefault(int(e), []).append(i)
    if len(conteo) != len(marcos):
        raise SystemExit(f"{pdf.name}: el PDF tiene {len(conteo)} marcos y el .tex {len(marcos)}")
    paginas: list[Pagina] = []
    errores = []
    for marco in marcos:
        idx = conteo.get(marco.numero, [])
        if len(idx) != len(marco.segmentos):
            errores.append(f"  marco {marco.numero} «{marco.titulo}»: {len(idx)} páginas, "
                           f"{len(marco.segmentos)} bloques de narración")
            continue
        for i, texto in zip(idx, marco.segmentos):
            paginas.append(Pagina(i, marco, texto))
    if errores:
        raise SystemExit(f"{pdf.name}: narración y páginas no coinciden:\n" + "\n".join(errores))
    vacios = [f"{p.marco.numero}" for p in paginas if not p.texto]
    if vacios:
        print(f"  aviso: páginas sin narración en los marcos {', '.join(sorted(set(vacios)))}")
    return paginas


def para_voz(texto: str) -> str:
    for patron, rep in PRONUNCIACION:
        texto = re.sub(patron, rep, texto)
    return texto


def sintetizar(pagina: Pagina, cache: Path) -> None:
    if not pagina.texto:
        pagina.wav = None
        pagina.duracion = DURACION_SIN_NARRACION
        return
    voz = para_voz(pagina.texto)
    clave = hashlib.sha1(f"{VELOCIDAD_VOZ}|{SILENCIO_ANTES}|{SILENCIO_DESPUES}|{voz}".encode()).hexdigest()[:16]
    final = cache / f"{clave}.wav"
    if not final.exists():
        crudo = cache / f"{clave}.crudo.wav"
        ejecutar(["pico2wave", "-l", "es-ES", "-w", str(crudo),
                  f"<speed level='{VELOCIDAD_VOZ}'>{voz}</speed>"])
        ejecutar(["sox", str(crudo), "-r", "24000", str(final), "norm", "-2",
                  "pad", str(SILENCIO_ANTES), str(SILENCIO_DESPUES)])
        crudo.unlink()
    with wave.open(str(final)) as w:
        pagina.duracion = w.getnframes() / w.getframerate()
    pagina.wav = final


def silencio(segundos: float, ruta: Path) -> Path:
    if not ruta.exists():
        ejecutar(["sox", "-n", "-r", "24000", "-c", "1", "-b", "16", str(ruta), "trim", "0", f"{segundos}"])
    return ruta


def tiempo_srt(t: float) -> str:
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def trozos_subtitulo(texto: str, maximo: int = 84) -> list[str]:
    """Divide en frases y reparte cada frase larga en trozos de longitud parecida."""
    frases = [f for f in re.split(r"(?<=[.;:?!])\s+", texto) if f]
    trozos: list[str] = []
    for f in frases:
        if len(f) <= maximo:
            trozos.append(f)
            continue
        palabras = f.split()
        partes = -(-len(f) // maximo)              # techo de len/maximo
        objetivo = len(f) / partes
        actual: list[str] = []
        for w in palabras:
            if actual and len(" ".join(actual + [w])) > objetivo * 1.12 and len(trozos) >= 0:
                trozos.append(" ".join(actual))
                actual = [w]
            else:
                actual.append(w)
        if actual:
            if trozos and len(" ".join(actual)) < 18 and len(trozos[-1]) + len(" ".join(actual)) < maximo + 20:
                trozos[-1] = trozos[-1] + " " + " ".join(actual)
            else:
                trozos.append(" ".join(actual))
    return trozos


def envolver(linea: str, ancho: int = 46) -> str:
    if len(linea) <= ancho:
        return linea
    mitad = len(linea) // 2
    izq, der = linea.rfind(" ", 0, mitad + 8), linea.find(" ", mitad - 8)
    corte = izq if izq > 0 and (der < 0 or mitad - izq <= der - mitad) else der
    return linea[:corte] + "\n" + linea[corte + 1:] if corte > 0 else linea


def escribir_srt(paginas: list[Pagina], ruta: Path) -> None:
    t0, n, lineas = 0.0, 0, []
    for p in paginas:
        if p.texto:
            hablado = p.duracion - SILENCIO_ANTES - SILENCIO_DESPUES
            trozos = trozos_subtitulo(p.texto)
            total = sum(len(x) for x in trozos) or 1
            t = t0 + SILENCIO_ANTES
            for tr in trozos:
                d = hablado * len(tr) / total
                n += 1
                lineas.append(f"{n}\n{tiempo_srt(t)} --> {tiempo_srt(t + d - 0.05)}\n{envolver(tr)}\n")
                t += d
        t0 += p.duracion
    ruta.write_text("\n".join(lineas), encoding="utf-8")


def escribir_guion(paginas: list[Pagina], titulo: str, ruta: Path) -> None:
    out = [f"# {titulo}", "",
           "Guion de narración generado a partir de la fuente beamer. Cada bloque corresponde "
           "a una página (paso) de la diapositiva; el tiempo indica cuándo empieza en el video.", ""]
    t, actual = 0.0, None
    for p in paginas:
        if p.marco is not actual:
            actual = p.marco
            out += [f"## {actual.numero}. {actual.titulo}", ""]
        m, s = divmod(int(t), 60)
        if p.texto:
            out += [f"**[{m:02d}:{s:02d}]** {p.texto}", ""]
        t += p.duracion
    m, s = divmod(int(t), 60)
    out += [f"*Duración total: {m} min {s:02d} s.*", ""]
    ruta.write_text("\n".join(out), encoding="utf-8")


def escapar_ffmetadata(texto: str) -> str:
    return re.sub(r"([=;#\\\n])", r"\\\1", texto)


def escribir_capitulos_mp4(paginas: list[Pagina], titulo: str, ruta: Path) -> None:
    out = [";FFMETADATA1", f"title={titulo}", "artist=Guía de topología general", "language=spa", ""]
    t, actual, inicio = 0.0, None, 0.0
    marcas = []
    for p in paginas:
        if p.marco is not actual:
            if actual is not None:
                marcas.append((inicio, t, actual.titulo))
            actual, inicio = p.marco, t
        t += p.duracion
    marcas.append((inicio, t, actual.titulo))
    for a, b, tit in marcas:
        out += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={int(a * 1000)}", f"END={int(b * 1000)}",
                f"title={escapar_ffmetadata(tit)}", ""]
    ruta.write_text("\n".join(out), encoding="utf-8")


def procesar(tex_path: Path, solo_pdf: bool) -> None:
    tex = tex_path.read_text(encoding="utf-8")
    archivo, titulo = metadatos(tex)
    print(f"== {tex_path.name} -> {archivo}")
    obra = OBRA / tex_path.stem
    pdf = compilar(tex_path, obra / "pdf")
    marcos = analizar_marcos(tex)
    paginas = emparejar(pdf, marcos)
    print(f"  {len(marcos)} marcos, {len(paginas)} páginas")
    if solo_pdf:
        return
    img = obra / "img"
    if img.exists():
        shutil.rmtree(img)
    img.mkdir(parents=True)
    ejecutar(["pdftoppm", "-png", "-scale-to-x", str(ANCHO), "-scale-to-y", str(ALTO),
              str(pdf), str(img / "p")])
    pngs = sorted(img.glob("p-*.png"))
    if len(pngs) != len(paginas):
        raise SystemExit("Número de imágenes distinto del de páginas")
    cache = OBRA / "voz"
    cache.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(lambda p: sintetizar(p, cache), paginas))
    # Audio completo
    lista_audio = []
    for p in paginas:
        lista_audio.append(str(p.wav) if p.wav else str(silencio(p.duracion, cache / "silencio.wav")))
    audio = obra / "audio.wav"
    ejecutar(["sox", *lista_audio, str(audio)])
    # Lista de imágenes con duración (demuxer concat de ffmpeg)
    lista = ["ffconcat version 1.0"]
    for p in paginas:
        lista += [f"file '{pngs[p.indice]}'", f"duration {p.duracion:.3f}"]
    lista.append(f"file '{pngs[paginas[-1].indice]}'")
    (obra / "imagenes.ffconcat").write_text("\n".join(lista) + "\n", encoding="utf-8")
    SUBTITULOS.mkdir(exist_ok=True)
    GUIONES.mkdir(exist_ok=True)
    srt = SUBTITULOS / f"{archivo}.srt"
    escribir_srt(paginas, srt)
    escribir_guion(paginas, titulo, GUIONES / f"{archivo}.md")
    meta = obra / "capitulos.txt"
    escribir_capitulos_mp4(paginas, titulo, meta)
    salida = RAIZ / f"{archivo}.mp4"
    ejecutar(["ffmpeg", "-y", "-loglevel", "error",
              "-f", "concat", "-safe", "0", "-i", str(obra / "imagenes.ffconcat"),
              "-i", str(audio), "-i", str(srt), "-i", str(meta),
              "-map", "0:v", "-map", "1:a", "-map", "2:s", "-map_metadata", "3", "-map_chapters", "3",
              "-vf", f"fps={FPS},format=yuv420p",
              "-c:v", "libx264", "-preset", "medium", "-tune", "stillimage", "-crf", "23",
              "-g", str(FPS * 30),
              "-c:a", "aac", "-b:a", "56k", "-ac", "1",
              "-c:s", "mov_text", "-metadata:s:s:0", "language=spa", "-metadata:s:a:0", "language=spa",
              "-movflags", "+faststart", "-shortest", str(salida)])
    total = sum(p.duracion for p in paginas)
    print(f"  {salida.name}: {int(total // 60)} min {int(total % 60):02d} s, "
          f"{salida.stat().st_size / 1e6:.1f} MB")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("capitulos", nargs="*", help="p. ej. cap00 cap05 (por defecto, todos)")
    ap.add_argument("--solo-pdf", action="store_true", help="solo compilar y verificar la narración")
    args = ap.parse_args()
    fuentes = (sorted(FUENTE.glob("cap*.tex")) + sorted(FUENTE.glob("repaso*.tex"))
               + sorted(FUENTE.glob("solucionario*.tex")))
    if args.capitulos:
        fuentes = [f for f in fuentes if f.stem in args.capitulos]
    if not fuentes:
        raise SystemExit("No hay fuentes que procesar")
    for f in fuentes:
        procesar(f, args.solo_pdf)


if __name__ == "__main__":
    main()
