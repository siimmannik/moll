#!/bin/bash
set -e; cd "$(dirname "$0")/.."
{ echo "const V54=(()=>{"; cat src/v54/[a-y]_*.js src/v54/z_end.js; echo "})();"; } > src/v54.js
node --check src/v54.js
cp src/index_v53_backup.html /tmp/i.html; cp src/themes.js /tmp/themes.js
python3 tools/patch_v54.py src/v54.js src/v54.css src/v54_maps.js /tmp/i.html /tmp/themes.js
python3 tools/patch_v56.py /tmp/i.html src/v56.js src/v56.css
python3 tools/patch_v58.py /tmp/i.html src/v58.js src/vm.js src/v61.js src/v65.js src/perf.js
python3 tools/patch_v64.py /tmp/i.html
python3 tools/patch_v66.py /tmp/i.html
python3 tools/patch_v67.py /tmp/i.html
python3 tools/patch_i18n.py /tmp/i.html
cp /tmp/i.html src/index.html
node tools/check_i18n.js
cd build && node build.mjs 2>&1 | tail -2
