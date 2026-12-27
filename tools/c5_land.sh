#!/bin/bash
# 用法：c5_land.sh <册> <页级包标签> "<why>"  落册三项闸已由 roundcheck 核；遇错即停（--no-publish）
set -e
V=$1; PK=$2; WHY=${3:-"C5 对位断裂钉修页级重放"}
cd ${WSDIR:-/home/user/988g89tszv-han-shu-wen-yuan-ge}
export GUJI_ACTOR=WYG-汉书02 GUJI_JOBS_WHO=WYG GUJI_WORKSPACE=$PWD GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
G=/root/bin/gj; G="$G guji"
rm -rf products/$V; $G products pack fetch $V -w . --label $PK | tail -1
$G products pack promote $V -w . --label $PK --main --why "$WHY" | tail -3
rm -rf products/$V; $G products pack fetch $V -w . | tail -1
$G source pull $V -w . | tail -1
$G uid advance $V -w . | tail -2
$G uid anchor-fill --ai $V -w . --write | tail -2
$G db sync -w . > /tmp/dbsync-$V.log 2>&1 || true
$G db status -w . | grep -E '"unpushed"|behind' || true
GUJI_ALLOW_NO_EVENTS=1 $G land $V -w . --apply --no-publish 2>&1 | tail -12
