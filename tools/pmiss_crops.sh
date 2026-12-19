#!/bin/bash
# 汉书02线：P-MISS 清单逐册取 main 包与原图，出叠框拼图到 /tmp/pm/<册>_NN.jpg
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
for v in $(cut -f1 reports/切分漏检/P-MISS清单.tsv | sort -u); do
  case " 02 05 07 11 12 13 21 28 29 " in *" $v "*) mine=1;; *) mine=0;; esac
  [ $mine = 0 ] && { /root/bin/gj guji products pack fetch $v -w . >/dev/null 2>&1; /root/bin/gj guji source pull $v -w . >/dev/null 2>&1; }
  awk -F'\t' -v v=$v '$1==v{print $1"\t"$2}' reports/切分漏检/P-MISS清单.tsv > /tmp/pm/$v.tsv
  python3 tools/cellq_crops.py /tmp/pm/$v.tsv /tmp/pm/${v}_ 10 2>&1 | tail -1
  [ $mine = 0 ] && rm -rf products/$v
done
echo done > /tmp/pm/DONE
