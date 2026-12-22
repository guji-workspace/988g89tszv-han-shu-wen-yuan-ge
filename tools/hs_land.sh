#!/bin/bash
# 用法：tools/hs_land.sh <册> <页级包标签> "<why>"   落册三项闸已由人核；遇错即停
set -eo pipefail
V=$1; PK=$2; WHY=${3:-"批D页级重放 v0.11.29 开关表7b31763b"}
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
G=/home/user/gj.sh
rm -rf products/$V; $G products pack fetch $V -w /home/user/988g89tszv-han-shu-wen-yuan-ge --label $PK | tail -1
N_L2=$(grep -l '"l2_unavailable": true' products/$V/char_decide/p*.json 2>/dev/null | wc -l || true)
[ "$N_L2" = "0" ] || { echo "✗ 落册前自检：$V 有 $N_L2 页 char_decide 记 l2_unavailable（查 GUJI_CTX_ENCODER_DIR／torch 版本修环境重跑，不落册）"; exit 3; }
$G products pack promote $V -w /home/user/988g89tszv-han-shu-wen-yuan-ge --label $PK --main --why "$WHY" | tail -3
rm -rf products/$V; $G products pack fetch $V -w /home/user/988g89tszv-han-shu-wen-yuan-ge | tail -1
$G source pull $V -w /home/user/988g89tszv-han-shu-wen-yuan-ge | tail -1
$G uid advance $V -w /home/user/988g89tszv-han-shu-wen-yuan-ge --no-book-text | tail -2
$G uid anchor-fill --ai $V -w /home/user/988g89tszv-han-shu-wen-yuan-ge --write | tail -2
$G db sync -w /home/user/988g89tszv-han-shu-wen-yuan-ge > /tmp/dbsync-$V.log 2>&1 || true
$G db status -w /home/user/988g89tszv-han-shu-wen-yuan-ge | grep -E '"unpushed"|behind'
GUJI_ALLOW_NO_EVENTS=1 $G land $V -w /home/user/988g89tszv-han-shu-wen-yuan-ge --apply --no-publish 2>&1 | tail -15
# P1 收尾（12-21 CV3/CV4 定）：补 3c 候选（ctx 版，本机跑）→ 退回格号错位的待审条目重挂 u → 推库；不加 --sync（不触发发站）
$G pending cands $V -w /home/user/988g89tszv-han-shu-wen-yuan-ge 2>&1 | grep -E "^$V " | cut -c1-150
$G pending remap $V --apply -w /home/user/988g89tszv-han-shu-wen-yuan-ge 2>&1 | grep -E "^$V " | cut -c1-150
$G db sync -w /home/user/988g89tszv-han-shu-wen-yuan-ge > /tmp/dbsync2-$V.log 2>&1 || tail -3 /tmp/dbsync2-$V.log
$G db status -w /home/user/988g89tszv-han-shu-wen-yuan-ge | grep -E '"unpushed"|behind'
