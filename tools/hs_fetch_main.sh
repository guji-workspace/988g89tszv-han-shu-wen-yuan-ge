#!/bin/bash
# 用法：tools/hs_fetch_main.sh <册…>  取 main 产物包到 /tmp/pkmain/<册>（叠框看图用）
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_WORKSPACE=$PWD GUJI_ACTOR=WYG-汉书01 GUJI_JOBS_WHO=WYG GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export 2>/dev/null)"
mkdir -p /tmp/pkmain
for V in "$@"; do [ -f /tmp/pkmain/$V/row_segment/p0002.json ] && continue; rm -rf /tmp/pkmain/$V; timeout 200 /home/user/gj.sh products pack fetch $V -w . --to /tmp/pkmain >/dev/null 2>&1; done
