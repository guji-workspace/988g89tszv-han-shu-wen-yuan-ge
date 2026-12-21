#!/bin/bash
# 用法：tools/p1_baseline.sh <册…>   汉书01线 P1 基线（common3）后台分批；结果 /home/user/work/p1base/<册>.json，已有的跳过
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export 2>/dev/null)"
export GUJI_MANAGER_VERSION=0.8.29 GUJI_WORKSPACE=/home/user/988g89tszv-han-shu-wen-yuan-ge GUJI_ACTOR=WYG-HS01 GUJI_JOBS_WHO=WYG GUJI_AUTO_ONLINE_LISTS=0 PYTHONPATH=/home/user/guji-manager
cd $GUJI_WORKSPACE
exec /root/.guji/runtimes/manager-0.8.29-cee10af0548b/bin/python tools/p1_baseline.py "$@"
