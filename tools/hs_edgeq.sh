#!/bin/bash
# 用法：tools/hs_edgeq.sh <册> <新包根>  候选页上新包的 cut-gate≥0.8 扫描 → /home/user/cq_out/edge_<册>.tsv（对照旧 /home/user/cq_out/<册>.tsv）
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
RT=/root/.guji/runtimes/manager-0.8.29-cee10af0548b
export PATH=$RT/bin:$PATH GUJI_WORKSPACE=$PWD
V=$1; R=$2
P=$(python3 -c "import json;print(','.join(str(x[0]) for x in json.load(open('/home/user/edge_out/filtered.json'))['$V']))")
python /home/user/open-guji-cv/scripts/cellq_scan.py -w . --book $V --pages $P --products $R --net cellq_v1 --min 0.8 --out /home/user/cq_out/edge_$V.tsv 2>&1 | tail -1
