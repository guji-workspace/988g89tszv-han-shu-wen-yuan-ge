#!/bin/bash
# 汉书02线：cut-gate(cellq_v1) min0.3 全分数段扫描，36–53 册（01–35 已由汉书01线扫）。用法: hs02_cq03_scan.sh <册…>  输出 /home/user/cq03/<册>.tsv
cd /tmp/cews
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
RT=/root/.guji/runtimes/manager-0.8.30-16d61891ab0a
export PATH=$RT/bin:$PATH GUJI_WORKSPACE=$PWD GUJI_ACTOR=WYG-汉书02 GUJI_JOBS_WHO=WYG GUJI_AUTO_ONLINE_LISTS=0 GUJI_DATA_HOME=/tmp/gdh2
mkdir -p /home/user/cq03 /tmp/cqprod
for V in "$@"; do
  [ -s /home/user/cq03/$V.tsv ] && continue
  rm -rf /tmp/cqprod/$V
  guji products pack fetch $V -w . --to /tmp/cqprod >/dev/null 2>&1
  guji source pull $V -w . >/dev/null 2>&1
  python /home/user/open-guji/cv-dev/scripts/cellq_scan.py -w . --book $V --products /tmp/cqprod --net cellq_v1 --min 0.3 --out /home/user/cq03/$V.tsv > /home/user/cq03/$V.log 2>&1 || echo "扫描失败 $V" >> /home/user/cq03/fail.log
  rm -rf /tmp/cqprod/$V
  echo "DONE $V $(date -u +%T) $(tail -1 /home/user/cq03/$V.log)" >> /home/user/cq03/summary.log
done
