#!/bin/bash
# 汉书02线：R-HI95 抽样格出叠框拼图到 /tmp/hi/<册>_NN.jpg（输入 /tmp/hi/sample.tsv）
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
for v in $(cut -f1 /tmp/hi/sample.tsv | sort -u); do
  [ -d products/$v ] && had=1 || had=0
  [ $had = 0 ] && { /root/bin/gj guji products pack fetch $v -w . >/dev/null 2>&1; /root/bin/gj guji source pull $v -w . >/dev/null 2>&1; }
  awk -F'\t' -v v=$v '$1==v{print $1"\t"$2}' /tmp/hi/sample.tsv > /tmp/hi/$v.tsv
  python3 tools/cellq_crops.py /tmp/hi/$v.tsv /tmp/hi/${v}_ 10 2>&1 | tail -1
  [ $had = 0 ] && rm -rf products/$v
done
echo done > /tmp/hi/DONE
