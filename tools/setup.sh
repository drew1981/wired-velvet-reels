#!/bin/bash
# Prepara l'ambiente per generare i reel con la web app Ambient ASCII (Chrome headless + font IBM Plex Mono).
set -e
BASE="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"   # cartella che contiene il repository
python3 -c "import playwright" 2>/dev/null || pip install --break-system-packages -q playwright
pip install --break-system-packages -q fonttools brotli
mkdir -p /tmp/fontpkg && cd /tmp/fontpkg
[ -d package ] || { npm pack @fontsource/ibm-plex-mono --silent >/dev/null && tar xzf *.tgz; }
mkdir -p "$BASE/ascii/out/final"
echo "setup ok"
