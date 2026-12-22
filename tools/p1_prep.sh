#!/bin/bash
# 用法 p1_prep.sh <册> <整册重放单号>：取旧包(p1-before-main)与新包到 /tmp/p<册>old|new，指纹、p1_cmp、文意筛查 A 档非组裁决确认格的上下文
cd /home/user/988g89tszv-han-shu-wen-yuan-ge; v=$1; j=$2; G=/home/user/gj.sh
N=$($G job show $j 2>&1 | grep "结果 pack" | tail -1 | awk '{print $3}'); O=$(grep -E "^$v\s+p1-before-main" 经验/批量单号.tsv | tail -1 | cut -f3)
echo "新 $N  旧 $O"
rm -rf /tmp/p${v}new /tmp/p${v}old
$G products pack fetch $v -w . --label $N --to /tmp/p${v}new >/dev/null 2>&1; $G products pack fetch $v -w . --label $O --to /tmp/p${v}old >/dev/null 2>&1
f=$(ls /tmp/p${v}new/$v/glyph_match | head -3 | tail -1)
grep -o '"db_fingerprint":"[0-9a-f]*"' /tmp/p${v}old/$v/glyph_match/$f /tmp/p${v}new/$v/glyph_match/$f | head -2
python3 tools/p1_cmp.py /tmp/p${v}old/$v /tmp/p${v}new/$v | cut -c1-900
python3 /home/user/ai-team/domain/CV/A24/开关缺省开扫描-1221/scan_wenyi_ref.py /tmp/p${v}new $v --out /tmp/wy$v.tsv 2>&1 | tail -1
C=$(awk -F'\t' 'NR>1 && $9=="A" { split($13,g,"/"); if (g[1]=="keep" && g[2]==$3) next; print $2}' /tmp/wy$v.tsv | tr '\n' ' '); echo "A档待判: [$C]"
[ -n "$C" ] && python3 tools/p1_ctx.py /tmp/p${v}new/$v $C | cut -c1-120
