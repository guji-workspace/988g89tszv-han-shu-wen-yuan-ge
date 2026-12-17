#!/bin/bash
# 汉书02线 云会话包装：解出令牌进环境（不落盘），钉 manager 0.8.29（releases/latest 指旧版）
# 前置：add_repo sheldonlidev/guji-dev-secret 克隆到 /home/user/guji-dev-secret；
#       GUJI_MANAGER_VERSION=0.8.29 python3 <guji-agent>/plugins/guji/mcp/runtime.py setup；
#       cv v0.11.29 检出后 <runtime>/bin/python -m pip install -e "<cv>[datastore]"
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)"
export GUJI_ACTOR=WYG-汉书02 GUJI_JOBS_WHO=WYG GUJI_WORKSPACE=${GUJI_WORKSPACE:-/home/user/988g89tszv-han-shu-wen-yuan-ge} GUJI_AUTO_ONLINE_LISTS=0
export PATH=$(ls -d /root/.guji/runtimes/manager-0.8.29-*/bin | head -1):$PATH
exec "$@"
