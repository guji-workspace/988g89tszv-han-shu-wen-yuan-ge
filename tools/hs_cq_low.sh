#!/bin/bash
# 用法: tools/hs_cq_low.sh <册…>  汉书 cut-gate 全分数段（min 0.3）扫描（三国志线判据，cv scripts/cellq_scan.py）→ /home/user/work/cq_low/<册>.tsv
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_MANAGER_VERSION=0.8.29 GUJI_WORKSPACE=$PWD GUJI_ACTOR=WYG-汉书01 GUJI_JOBS_WHO=WYG GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export 2>/dev/null)"
RT=/root/.guji/runtimes/manager-0.8.29-cee10af0548b/bin
mkdir -p /home/user/work/cq_low /tmp/cqprod
for V in "$@"; do
  [ -s /home/user/work/cq_low/$V.tsv ] && continue
  rm -rf /tmp/cqprod/$V
  /home/user/gj.sh products pack fetch $V --to /tmp/cqprod >/dev/null 2>&1
  [ -d data_full/$V ] || /home/user/gj.sh source pull $V -w . >/dev/null 2>&1
  $RT/python /home/user/open-guji-cv/scripts/cellq_scan.py -w . --book $V --products /tmp/cqprod --net cellq_v1 --min 0.3 --out /home/user/work/cq_low/$V.tsv > /home/user/work/cq_low/$V.log 2>&1 || echo "扫描失败 $V" >> /home/user/work/cq_low/fail.log
  rm -rf /tmp/cqprod/$V
done
echo DONE "$@" >> /home/user/work/cq_low/summary.log
