#!/usr/bin/env python3
"""汉书册 36–53 首跑前册配置（汉书02线 12-19）：册 yaml 钉 cv0.11.29、corpus 对齐底库 b42、page_switches、并把 wenyuange@24 相对书层 @19 的 12 个键写进册层。
用法：setup_vol_first_run.py <册> [--dry]     （先 guji db pull --force；做完 guji db sync -w .）
书层 groups 不能在册 yaml 写（BookConfigError），整书升 @24 会让 01–35 全册过期，所以只在 36–53 册层补这 12 键；将来整书升 @24 后这些成为 L2 冗余，可删。"""
import sys, re, json, subprocess, os
v = sys.argv[1]; dry = '--dry' in sys.argv
D = '/root/.guji-data/main/988g89tszv'
p = f'{D}/books/{v}.yaml'; t = open(p, encoding='utf-8').read()
if 'jiazhu_wide_guard' in t and 'roster_cols' in t:
    print(v, '已设过，跳过'); sys.exit(0)
need_wide = 'jiazhu_wide_guard' not in t
pinf = f'{D}/config/corpus-pack/pins/{v}.json'
rows = json.load(open(pinf))['rows']
if rows[-1]['global'] != 42 or rows[-1]['book'] != 4:
    if not dry:
        subprocess.run(['/root/bin/gj', 'guji', 'corpus', 'pin', '--vol', v, '--global-ver', '42', '--book-ver', '4', '--note', 'WYG 汉书02线 12-19：首跑前对齐 cv0.11.29 底库 b42（与 01–35 同）', '-w', '/home/user/988g89tszv-han-shu-wen-yuan-ge'], check=True)
    rows = json.load(open(pinf))['rows']
n = rows[-1]['n'] if rows[-1]['global'] == 42 else rows[-1]['n'] + 1
if not need_wide:
    t = t.replace('  cover: [1]\n', '  cover: [1]\n  roster_cols: {"2": [3, 4]}   # p2 校官职名拼页（汉书每册同式，01–35 中 23 册同写；12-19）\n', 1)
    t = t.replace('    page_map_pins: page_pins.jsonl\n', '    page_map_pins: page_pins.jsonl\n    roster_em: 135\n', 1)
    open(p, 'w', encoding='utf-8').write(t); print(v, '补 roster_cols/roster_em'); sys.exit(0)
t = re.sub(r'^cv_version: .*$', 'cv_version: "0.11.29"', t, flags=re.M)
t = re.sub(r'^corpus: \d+', f'corpus: {n}', t, flags=re.M)
if 'page_switches:' not in t:
    t = re.sub(r'^(corpus: \d+.*)$', r'\1\npage_switches: page_switches.jsonl', t, flags=re.M)
add = '''  # 12-19 汉书02线：wenyuange@24 相对书层 @19 多出的键写册层（册层不许写 groups，整书升 @24 会让 01–35 过期）；整书升 @24 后可删
  cell_shrink: {jiazhu_empty_half: true, jiazhu_tail_whole: true, patch_line_erase: {}}
  column_end: {strip_layers: {top: 1, bottom: 1}}
  column_warp: {top_layers: 1}
  cut_gate: {seal_no_hold: true, seam_band_erase: true}
'''
t = t.replace('  cover: [1]\n', '  cover: [1]\n  roster_cols: {"2": [3, 4]}   # p2 校官职名拼页（汉书每册同式，01–35 中 23 册同写；12-19）\n', 1)
t = t.replace('params:\n', 'params:\n' + add, 1)
t = t.replace('    blank_column_grid: true\n', '    blank_column_grid: true\n    jiazhu_wide_guard: true\n    no_table_raise_guard: true\n    page_map: pins\n    page_map_pins: page_pins.jsonl\n    roster_em: 135\n', 1)
if dry: print(t)
else: open(p, 'w', encoding='utf-8').write(t); print(v, 'corpus', n, '已写', p)
