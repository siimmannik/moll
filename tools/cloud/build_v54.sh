#!/bin/bash
set -e; cd /home/claude/moll
{ echo "/* ================= v54 ================= */"; echo "const V54=(()=>{"; cat v54/[a-y]_*.js v54/z_end.js; echo "})();"; } > v54.js
node --check v54.js
python3 tools/patch_v52.py orig/index.html /tmp/v52.html v52.js v52.css >/dev/null
python3 tools/patch_v53.py /tmp/v52.html /tmp/v54.html v53.js v53.css >/dev/null
python3 tools/patch_v54.py v54.js v54.css v54/maps.js /tmp/v54.html && cp /tmp/v54.html dist/index.html
