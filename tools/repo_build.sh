#!/bin/bash
# Ehitab mängu repo seest ja paneb tulemuse repo juurkausta (sealt võtab selle GitHub Pages).
# Käivita: bash tools/repo_build.sh
set -e; cd "$(dirname "$0")/.."
node tools/unpack_models.mjs
bash tools/rebuild.sh
cp dist/index.html index.html
cp dist/models/*.js models/
cp dist/vocals/* vocals/
cp -r build/static/. .
mkdir -p en; cp dist/en/index.html en/index.html
cp tools/helpers.js helpers.js
git status --short
