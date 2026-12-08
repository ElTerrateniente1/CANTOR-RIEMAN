"""Genera el video narrado «De la integral de Riemann al análisis funcional».

Pasos: (1) figuras PNG desde los PDF de analisis2/figuras; (2) narración con
Kokoro TTS (voz em_alex, español) frase por frase; (3) línea de tiempo; (4)
cuadros 1920x1080 con matplotlib en paralelo; (5) ffmpeg: video H.264 + AAC +
subtítulos (mov_text) + capítulos; además .srt, guion con tiempos y el archivo
de capítulos para la guía.

Uso:  python3 Video/generar_video.py  [--solo-audio] [--muestras]
Requiere: kokoro-onnx, soundfile, matplotlib, ffmpeg, pdftoppm y los modelos
kokoro-v1.0.int8.onnx y voices-v1.0.bin en $KOKORO_DIR.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from multiprocessing import Pool

import numpy as np
import soundfile as sf

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
BUILD = os.path.join(AQUI, "build")
sys.path.insert(0, AQUI)
from guion_video import ESCENAS, PRONUNCIACION  # noqa: E402

FPS = 24          # fps del video final
FPS_ANIM = 15     # cuadros por segundo efectivamente dibujados en animaciones
SR = 24000
PAUSA_FRASE = 0.28
PAUSA_BEAT = 0.55
INICIO_ESCENA = 0.5
FIN_ESCENA = 0.7
VOZ = "em_alex"
KOKORO_DIR = os.environ.get("KOKORO_DIR", os.path.join(BUILD, "tts_modelo"))

FIGURAS = ["a05_continua", "p11_monotona", "p04_darboux_2d", "p17_separable", "p18_region",
           "p20_secciones", "g10_proyeccion", "g08_riemann_lebesgue"]


def figuras_png():
    dst = os.path.join(BUILD, "fig")
    os.makedirs(dst, exist_ok=True)
    for n in FIGURAS:
        out = os.path.join(dst, n + ".png")
        src = os.path.join(RAIZ, "analisis2", "figuras", n + ".pdf")
        if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(src):
            subprocess.run(["pdftoppm", "-r", "220", "-png", "-singlefile", src, out[:-4]],
                           check=True)


def frases(texto):
    partes = re.split(r"(?<=[.?!:;])\s+", texto.strip())
    return [p for p in partes if p]


def para_voz(t):
    for k, v in PRONUNCIACION.items():
        t = re.sub(rf"\b{k}\b", v, t)
    return t


_kokoro = None


def tts(frase):
    """Devuelve el audio (float32, 24 kHz) de una frase, con caché en disco."""
    global _kokoro
    cache = os.path.join(BUILD, "tts")
    os.makedirs(cache, exist_ok=True)
    clave = hashlib.sha1((VOZ + "|" + para_voz(frase)).encode()).hexdigest()[:16]
    ruta = os.path.join(cache, clave + ".wav")
    if not os.path.exists(ruta):
        if _kokoro is None:
            from kokoro_onnx import Kokoro
            _kokoro = Kokoro(os.path.join(KOKORO_DIR, "kokoro-v1.0.int8.onnx"),
                             os.path.join(KOKORO_DIR, "voices-v1.0.bin"))
        audio, sr = _kokoro.create(para_voz(frase), voice=VOZ, speed=1.0, lang="es")
        assert sr == SR
        sf.write(ruta, audio, SR)
    audio, _ = sf.read(ruta, dtype="float32")
    return audio


def silencio(seg):
    return np.zeros(int(round(seg * SR)), dtype=np.float32)


def construir_linea_de_tiempo():
    """Audio global, subtítulos y lista de beats con tiempos."""
    pistas, subt, beats, capitulos = [], [], [], []
    t = 0.0
    total = len(ESCENAS)
    for k, esc in enumerate(ESCENAS, start=1):
        capitulos.append((t, esc["titulo"]))
        pistas.append(silencio(INICIO_ESCENA))
        t += INICIO_ESCENA
        for b, (texto, anim) in enumerate(esc["beats"]):
            t0 = t
            for j, fr in enumerate(frases(texto)):
                a = tts(fr)
                subt.append((t, t + len(a) / SR, fr))
                pistas.append(a)
                t += len(a) / SR
                pistas.append(silencio(PAUSA_FRASE))
                t += PAUSA_FRASE
            extra = PAUSA_BEAT + (FIN_ESCENA if b == len(esc["beats"]) - 1 else 0)
            pistas.append(silencio(extra))
            t += extra
            dur = t - t0
            if b == 0:
                dur += INICIO_ESCENA
                t0 -= INICIO_ESCENA
            beats.append({"escena": esc["id"], "titulo": esc["titulo"], "k": k, "total": total,
                          "b": b, "t0": t0, "dur": dur, "anim": anim})
    audio = np.concatenate(pistas)
    audio = audio / max(1e-6, np.abs(audio).max()) * 0.89
    return audio, subt, beats, capitulos, t


def tareas_de_cuadros(beats):
    """Lista de (ruta, duración) y tareas de dibujo."""
    lista, tareas = [], []
    cuadros = os.path.join(BUILD, "cuadros")
    os.makedirs(cuadros, exist_ok=True)
    for i, bt in enumerate(beats):
        anim = bt["anim"]
        dur = bt["dur"]
        if anim is None:
            A = dur
        else:
            A = min(anim, dur * 0.8)
        n = int(round(A * FPS_ANIM))
        if n >= 2:
            for j in range(n):
                u = j / (n - 1)
                ruta = os.path.join(cuadros, f"b{i:03d}_{j:04d}.png")
                tareas.append((bt["escena"], bt["titulo"], bt["k"], bt["total"], bt["b"], u, ruta))
                lista.append((ruta, 1.0 / FPS_ANIM))
            resto = dur - n / FPS_ANIM
            if resto > 1e-3:
                lista.append((lista[-1][0], resto))
        else:
            ruta = os.path.join(cuadros, f"b{i:03d}_fijo.png")
            tareas.append((bt["escena"], bt["titulo"], bt["k"], bt["total"], bt["b"], 1.0, ruta))
            lista.append((ruta, dur))
    return lista, tareas


def _dibujar(tarea):
    import escenas
    escena, titulo, k, total, b, u, ruta = tarea
    if os.path.exists(ruta):
        return ruta
    escenas.render(escena, titulo, k, total, b, u, ruta)
    return ruta


def hms(t, sep=","):
    h = int(t // 3600)
    m = int(t % 3600 // 60)
    s = t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d}{sep}{int(round((s - int(s)) * 1000)):03d}"


def partir(fr, ancho=64):
    if len(fr) <= ancho:
        return fr
    palabras = fr.split()
    mejor = None
    for i in range(1, len(palabras)):
        a, b = " ".join(palabras[:i]), " ".join(palabras[i:])
        d = abs(len(a) - len(b))
        if mejor is None or d < mejor[0]:
            mejor = (d, a + "\n" + b)
    return mejor[1]


def escribir_srt(subt, ruta):
    with open(ruta, "w", encoding="utf-8") as f:
        for i, (a, b, fr) in enumerate(subt, start=1):
            f.write(f"{i}\n{hms(a)} --> {hms(b)}\n{partir(fr)}\n\n")


def escribir_capitulos(capitulos, total, ruta_meta, ruta_tex, ruta_md, subt):
    with open(ruta_meta, "w", encoding="utf-8") as f:
        f.write(";FFMETADATA1\ntitle=De la integral de Riemann al análisis funcional\n")
        for i, (t, tit) in enumerate(capitulos):
            fin = capitulos[i + 1][0] if i + 1 < len(capitulos) else total
            f.write(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(t*1000)}\nEND={int(fin*1000)}\n"
                    f"title={tit}\n")
    with open(ruta_tex, "w", encoding="utf-8") as f:
        f.write("% Generado por Video/generar_video.py\n")
        f.write("\\section{Capítulos del video}\n")
        f.write("El video \\emph{De la integral de Riemann al análisis funcional} "
                f"(duración {int(total//60)}:{int(total%60):02d}) sigue este orden:\n")
        f.write("\\begin{center}\\small\\begin{tabular}{@{}rl@{}}\\toprule\n"
                "Tiempo & Capítulo\\\\\\midrule\n")
        for t, tit in capitulos:
            tit_tex = tit.replace("–", "--")
            f.write(f"{int(t//60)}:{int(t%60):02d} & {tit_tex}\\\\\n")
        f.write("\\bottomrule\\end{tabular}\\end{center}\n")
    with open(ruta_md, "w", encoding="utf-8") as f:
        f.write("# Guion del video: De la integral de Riemann al análisis funcional\n\n")
        f.write(f"Duración: {int(total//60)} min {int(total%60)} s. Voz: síntesis neural "
                "(Kokoro, voz `em_alex`, español). Subtítulos en `Riemann_a_Analisis_Funcional.srt`.\n\n")
        j = 0
        for i, (t, tit) in enumerate(capitulos):
            fin = capitulos[i + 1][0] if i + 1 < len(capitulos) else total
            f.write(f"## {i+1}. {tit}  ({int(t//60)}:{int(t%60):02d})\n\n")
            while j < len(subt) and subt[j][0] < fin:
                f.write(f"- `{hms(subt[j][0], '.')[3:8]}` {subt[j][2]}\n")
                j += 1
            f.write("\n")


def main():
    solo_audio = "--solo-audio" in sys.argv
    muestras = "--muestras" in sys.argv
    os.makedirs(BUILD, exist_ok=True)
    figuras_png()
    audio, subt, beats, capitulos, total = construir_linea_de_tiempo()
    print(f"duración total: {total/60:.2f} min, {len(beats)} beats, {len(subt)} frases")
    wav = os.path.join(BUILD, "narracion.wav")
    sf.write(wav, audio, SR)
    nombre = "Riemann_a_Analisis_Funcional"
    srt = os.path.join(AQUI, nombre + ".srt")
    escribir_srt(subt, srt)
    meta = os.path.join(BUILD, "capitulos.txt")
    escribir_capitulos(capitulos, total, meta, os.path.join(RAIZ, "analisis2", "capitulos_video.tex"),
                       os.path.join(AQUI, "guion.md"), subt)
    if solo_audio:
        return
    lista, tareas = tareas_de_cuadros(beats)
    if muestras:
        vistos, sel = set(), []
        for t in tareas:
            clave = (t[0], t[4])
            if clave not in vistos:
                vistos.add(clave)
                sel.append(t[:5] + (1.0, os.path.join(BUILD, f"muestra_{t[0]}_{t[4]}.png")))
        with Pool(4) as p:
            p.map(_dibujar, sel)
        return
    print(f"cuadros a dibujar: {len(tareas)}")
    with Pool(4) as p:
        for i, _ in enumerate(p.imap_unordered(_dibujar, tareas, chunksize=4)):
            if i % 250 == 0:
                print(f"  {i}/{len(tareas)}", flush=True)
    concat = os.path.join(BUILD, "concat.txt")
    with open(concat, "w") as f:
        for ruta, d in lista:
            f.write(f"file '{ruta}'\nduration {d:.5f}\n")
        f.write(f"file '{lista[-1][0]}'\n")
    salida = os.path.join(AQUI, nombre + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", concat,
           "-i", wav, "-i", srt, "-i", meta,
           "-map", "0:v", "-map", "1:a", "-map", "2:s", "-map_metadata", "3", "-map_chapters", "3",
           "-vf", f"fps={FPS},format=yuv420p,tpad=stop_mode=clone:stop_duration=3", "-c:v", "libx264", "-preset", "medium",
           "-crf", "24", "-tune", "stillimage", "-c:a", "aac", "-b:a", "128k",
           "-c:s", "mov_text", "-metadata:s:s:0", "language=spa",
           "-metadata:s:a:0", "language=spa", "-movflags", "+faststart", "-t", f"{total:.3f}", salida]
    subprocess.run(cmd, check=True)
    print("listo:", salida, f"{os.path.getsize(salida)/1e6:.1f} MB")
    json.dump({"duracion_s": total, "capitulos": capitulos}, open(os.path.join(BUILD, "info.json"), "w"),
              ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
