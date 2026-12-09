# MÖLL

3D areenimäng brauseris: https://moll.cofoundergame.com/

Online-mäng: loo tuba ja saada sõbrale link.

## Arendus

Lähtekood ja ehitus on samas repos:

- `src/` – mängu kood (tuum `index_v53_backup.html`, kihid `v54/`, `v56.js`, `v58.js`, `v61.js`, `v65.js`, `vm.js`, stiilid `themes.js`)
- `tools/` – ehitus (`rebuild.sh`, `patch_*.py`) ja testide abifailid
- `build/` – pakkija (`build.mjs`), teegid (`vendor/`), ikoonid ja manifest (`static/`)
- `blender/` – mudelite skriptid
- juurkaust (`index.html`, `models/`, `vocals/`) – ehitatud mäng, mida näitab GitHub Pages

Muudatuse tegemine: muuda faile kaustas `src/`, siis

    bash tools/repo_build.sh

See ehitab mängu ja uuendab juurkausta `index.html`-i. Juurkausta `index.html`-i käsitsi ei muudeta. Vaja on Node'i ja Python 3.
