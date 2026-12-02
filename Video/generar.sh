#!/usr/bin/env bash
# Renderiza uno o varios capítulos a 1080p30 y copia el .mp4 y el .srt a Video/.
# Uso: VOZ_DIR=/ruta/vits-piper-es_MX-claude-high bash Video/generar.sh cap01_cinematica Cap01Cinematica [...]
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
MEDIA="${MEDIA_DIR:-$AQUI/.media}"
MANIM="${MANIM:-manim}"
export CACHE_VOZ="${CACHE_VOZ:-$AQUI/.cache_voz}"
: "${VOZ_DIR:?Defina VOZ_DIR con la carpeta del modelo de voz Piper}"
cd "$AQUI/fuentes"
while [ $# -ge 2 ]; do
  archivo="$1"; escena="$2"; shift 2
  "$MANIM" -r 1920,1080 --fps 30 --media_dir "$MEDIA" "$archivo.py" "$escena"
  # Normaliza el volumen a -16 LUFS sin recodificar el video
  ffmpeg -v error -y -i "$MEDIA/videos/$archivo/1080p30/$escena.mp4" -c:v copy \
    -af loudnorm=I=-16:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 128k -movflags +faststart "$AQUI/$escena.mp4"
  cp "$MEDIA/videos/$archivo/1080p30/$escena.srt" "$AQUI/$escena.srt"
  echo "Listo: $AQUI/$escena.mp4"
done
