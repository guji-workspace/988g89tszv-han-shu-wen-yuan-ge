#!/usr/bin/env python3
"""落册前自检（汉书01线 12-22，05 p12/07 p116 教训）：候选包逐页格数 对 book-text main 的 NN.char.json 逐页格数，
base≥10 格且掉到 ≤50% 的页列出——这样的页一律「不换」（表页真字被新包 0 格覆盖）。
用法：p1_pagedrop_check.py <册> <包目录/册> [--ref origin/main]（在 book-text 仓或带 /home/user/book-text 副本跑）"""
import json, subprocess, sys, glob, os
v, root = sys.argv[1:3]
ref = sys.argv[sys.argv.index('--ref') + 1] if '--ref' in sys.argv else 'origin/main'
D = 'Book/s/z/v/988g89tszv/default'
t = subprocess.run(['git', '-C', '/home/user/book-text', 'show', f'{ref}:{D}/{v}.char.json'], capture_output=True, text=True).stdout
if not t: print(f'{v}: book-text {ref} 没有 char.json（首次落册，不比）'); sys.exit(0)
base = {q['page']: sum(len(c['cells']) for c in q['columns']) for q in json.loads(t)['pages']}
new = {}
for f in glob.glob(f'{root}/row_segment/p*.json'):
    p = int(os.path.basename(f)[1:5])
    try: new[p] = sum(len(c['cells']) for c in json.load(open(f))['cells']['columns'] if True)
    except Exception: pass
bad = [(p, base[p], new.get(p, 0)) for p in sorted(base) if base[p] >= 10 and new.get(p, 0) <= base[p] * 0.5]
print(f'{v}: 落册前掉格页 {len(bad)}：', bad)
