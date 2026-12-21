#!/bin/bash
# 用法：tools/hs_land.sh <册> <页级包标签> "<why>"   落册三项闸已由人核；遇错即停
set -e
V=$1; PK=$2; WHY=${3:-"批D页级重放 v0.11.29 开关表7b31763b"}
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
G=/home/user/gjh.sh
rm -rf products/$V; $G products pack fetch $V -w /home/user/guji-workspace/988g89tszv-han-shu-wen-yuan-ge --label $PK | tail -1
$G products pack promote $V -w /home/user/guji-workspace/988g89tszv-han-shu-wen-yuan-ge --label $PK --main --why "$WHY" | tail -3
rm -rf products/$V; $G products pack fetch $V -w /home/user/guji-workspace/988g89tszv-han-shu-wen-yuan-ge | tail -1
$G source pull $V -w /home/user/guji-workspace/988g89tszv-han-shu-wen-yuan-ge | tail -1
$G uid advance $V -w /home/user/guji-workspace/988g89tszv-han-shu-wen-yuan-ge --no-book-text | tail -2
$G uid anchor-fill --ai $V -w /home/user/guji-workspace/988g89tszv-han-shu-wen-yuan-ge --write | tail -2
$G db sync -w /home/user/guji-workspace/988g89tszv-han-shu-wen-yuan-ge > /tmp/dbsync-$V.log 2>&1 || true
$G db status -w /home/user/guji-workspace/988g89tszv-han-shu-wen-yuan-ge | grep -E '"unpushed"|behind'
GUJI_ALLOW_NO_EVENTS=1 $G land $V -w /home/user/guji-workspace/988g89tszv-han-shu-wen-yuan-ge --apply --no-publish 2>&1 | tail -15
