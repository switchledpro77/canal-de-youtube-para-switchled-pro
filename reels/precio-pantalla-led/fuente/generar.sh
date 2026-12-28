#!/usr/bin/env bash
# Regenera ../precio-pantalla-led-reel.mp4. Requiere ffmpeg, python3, Node con Playwright (Chromium) y la fuente Inter.
set -euo pipefail
cd "$(dirname "$0")"
M=vits-piper-es_MX-claude-high
[ -d ../../.herramientas/venv ] || { python3 -m venv ../../.herramientas/venv; ../../.herramientas/venv/bin/pip -q install piper-tts soundfile numpy; }
[ -d ../../.herramientas/modelo/$M ] || { mkdir -p ../../.herramientas/modelo; curl -fsSL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/$M.tar.bz2 | tar xj -C ../../.herramientas/modelo; }
../../.herramientas/venv/bin/python voz.py      # narración y tiempos (tl.json)
../../.herramientas/venv/bin/python musica.py   # mezcla con música y efectos
node render.js               # animación en 4 partes
printf "file 'p%d.mp4'\n" 0 1 2 3 > partes.txt
ffmpeg -y -v error -f concat -i partes.txt -i mix.wav -c:v copy -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest ../precio-pantalla-led-reel.mp4
