#!/usr/bin/env python3
"""P1 预备（汉书02线）：删册 yaml 里与组 wenyuange@25 同值的 12 个键（12-19 写入册层的 @24 相对 @19 多出键），
保留册层独有键（row_segment.layout_prior / blank_column_grid / roster_em 等）。只做文本级删除，随后必须 `guji config lint <册>` L3 零命中。
用法：p1_strip_yaml_02.py <册 yaml 路径…>；幂等。"""
import re, sys
DROP_LINES = [
    r"^\s*# 12-19 汉书02线：wenyuange@24 相对书层 @19 多出的键写册层.*$",
    r"^\s*cell_shrink: \{jiazhu_empty_half: true, jiazhu_tail_whole: true, patch_line_erase: \{\}\}\s*$",
    r"^\s*column_end: \{strip_layers: \{top: 1, bottom: 1\}\}\s*$",
    r"^\s*column_warp: \{top_layers: 1\}\s*$",
    r"^\s*cut_gate: \{seal_no_hold: true, seam_band_erase: true\}\s*$",
    r"^\s{4}jiazhu_wide_guard: true\s*$",
    r"^\s{4}no_table_raise_guard: true\s*$",
    r"^\s{4}page_map: pins\s*$",
    r"^\s{4}page_map_pins: page_pins\.jsonl\s*$",
]
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read().split("\n")
    out = [ln for ln in s if not any(re.match(r, ln) for r in DROP_LINES)]
    n = len(s) - len(out)
    open(p, "w", encoding="utf-8").write("\n".join(out))
    print(p, "删", n, "行")
