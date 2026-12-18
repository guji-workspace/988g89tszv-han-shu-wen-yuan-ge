#!/bin/bash
# 少见字快审取数：对聚类涉及的册取★main 包＋原图，再统一裁图。用法：rare_prep.sh  （读 reports/少见字备料/少见字聚类-1218.tsv）
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
VOLS=$(python3 - <<'PY'
import csv
s=set()
for r in csv.DictReader(open('reports/少见字备料/少见字聚类-1218.tsv'),delimiter='\t'):
    for x in r['格号'].split(): s.add(int(x.split(':')[0]))
print(' '.join('%02d'%v for v in sorted(s)))
PY
)
for V in $VOLS; do
  echo "== $V $(date +%T)"
  rm -rf products/$V
  /home/user/gj.sh products pack fetch $V -w . 2>&1 | tail -1
  [ -d /tmp/img$V ] || /home/user/gj.sh source pull $V -w . --to /tmp/img$V 2>&1 | tail -1
done
echo DONE
