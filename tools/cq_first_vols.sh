#!/bin/bash
# 汉书02线：首跑册 cut-gate(cellq)≥0.8 扫描。用法 cq_first_vols.sh <册…> → /home/user/cq36/<册>.tsv
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
RT=$(ls -d /root/.guji/runtimes/manager-0.8.30-* | head -1)
export PATH=$RT/bin:$PATH GUJI_WORKSPACE=$PWD GUJI_ACTOR=WYG-汉书02 GUJI_JOBS_WHO=WYG GUJI_AUTO_ONLINE_LISTS=0
mkdir -p /home/user/cq36 /tmp/cqprod
for V in "$@"; do
  [ -s /home/user/cq36/$V.tsv ] && continue
  rm -rf /tmp/cqprod/$V
  guji products pack fetch $V -w . --to /tmp/cqprod >/dev/null 2>&1
  ls data_full/$V >/dev/null 2>&1 || guji source pull $V -w . >/dev/null 2>&1
  python /home/user/open-guji/cv-0.11.29/scripts/cellq_scan.py -w . --book $V --products /tmp/cqprod --net cellq_v1 --min 0.8 --out /home/user/cq36/$V.tsv > /home/user/cq36/$V.log 2>&1 || echo "扫描失败 $V" >> /home/user/cq36/fail.log
  rm -rf /tmp/cqprod/$V
  echo "DONE $V $(date -u +%T)" >> /home/user/cq36/summary.log
done
