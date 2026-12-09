#!/bin/bash
curl -s -o /dev/null http://127.0.0.1:8765/index.html || { cd /home/claude/moll/dist && setsid nohup python3 -m http.server 8765 >/tmp/http.log 2>&1 < /dev/null & sleep 1; }
cd /home/claude/moll/tools && timeout ${TMO:-175} python3 pt.py "$1" 2>&1 | grep -v '^\s*at \|t_raekoda'
