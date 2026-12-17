#!/bin/bash
# usage: submit_pg.sh BOOK PAGES [extra]
B=$1; P=$2; shift 2
/root/bin/gj guji job submit --kind rerun --book $B --book-id 988g89tszv --cv v0.11.29 --ws-repo guji-workspace/988g89tszv-han-shu-wen-yuan-ge --pipeline guji_default --from border_detect --pages "$P" --env GUJI_CORPUS_DRIFT=warn --base main --manager-min 0.8.24 --note "批D页级重放 v0.11.29 开关表7b31763b" --why "汉书02线 批D页级重放 cv0.11.29" "$@"
