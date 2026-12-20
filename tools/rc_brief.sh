#!/bin/bash
# 用法 rc_brief.sh <roundcheck单号…>：一行摘要（通过/gate、A/B 放行与人裁、逐格）
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_ACTOR=WYG-汉书02 GUJI_JOBS_WHO=WYG GUJI_WORKSPACE=$PWD
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
for J in "$@"; do
  T=$(/root/bin/gj guji job show $J 2>&1)
  echo "#$J $(echo "$T" | grep -m1 -E '^[▶✓✗…]' | awk '{print $2,$5}') | $(echo "$T" | grep -m1 -oE '通过｜gate 过[^｜]*｜[^｜]*|不通过[^｜]*' | cut -c1-120)"
  echo "$T" | grep -E '^\s+\| (A|B) \||逐格|缺人裁' | cut -c1-160
done
