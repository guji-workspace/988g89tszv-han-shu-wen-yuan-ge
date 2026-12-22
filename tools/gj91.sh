#!/bin/bash
# 汉书01线：manager 0.8.91（dev 源码经 PYTHONPATH 盖在 0.8.29 运行时上，磁盘紧装不了新运行时）
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export 2>/dev/null)"
export GUJI_ACTOR=WYG-HS01 GUJI_JOBS_WHO=WYG GUJI_WORKSPACE=/home/user/988g89tszv-han-shu-wen-yuan-ge GUJI_AUTO_ONLINE_LISTS=0 PYTHONPATH=/home/user/guji-manager
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
exec /root/.guji/runtimes/manager-0.8.29-cee10af0548b/bin/guji "$@"
