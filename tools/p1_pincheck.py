#!/usr/bin/env python3
"""整列钉（manual-cells）过时检查（汉书01线，12-22；CV2 令）：离线删钉后自动切，与带钉结果比。

用法：p1_pincheck.py <册> [<册>…] [--cv head|v0123] [--out pincheck.tsv]
每册：取 ★ main 包（只取一次）→ 离线数据目录副本里「带钉」「去掉本册全部钉」各跑一次 border_detect→row_segment（只跑有钉的页）
→ 逐钉比该列的格（kind、y0、y1）：格数、每条边界差 ≤6px 算同。输出 册:页:列、带钉格数、去钉格数、差异类。
离线副本：/tmp/off（见 /home/user/gjoff.sh、gjhead.sh；cv 取 PYTHONPATH，head＝/home/user/cv-dev，v0123＝/tmp/cv0123）。
不写中心库、不 push。
"""
import sys, os, json, glob, shutil, subprocess, argparse
from pathlib import Path

OFF = Path('/tmp/off')
ITEMS_CENTRAL = Path('/root/.guji-data/main/988g89tszv/feedback/verdicts/char-segmentation/manual-cells/items.jsonl')
ITEMS_OFF = OFF / 'data/main/988g89tszv/feedback/verdicts/char-segmentation/manual-cells/items.jsonl'
GJ = {'head': '/home/user/gjhead.sh', 'v0123': '/home/user/gjv0123.sh'}

def pins_by_vol():
    d = {}
    for l in open(ITEMS_CENTRAL, encoding='utf-8'):
        x = json.loads(l)
        if x.get('status') != 'active': continue
        a = x['anchor']; d.setdefault(a['book'], []).append((a['page'], a['col'], x))
    return d, [json.loads(l) for l in open(ITEMS_CENTRAL, encoding='utf-8')]

def sh(args, **kw):
    return subprocess.run(args, capture_output=True, text=True, **kw)

def main_label(v):
    r = sh(['/home/user/gjoff.sh', 'products', 'pack', 'list', v, '-w', '/tmp/off/ws'])
    for l in r.stdout.splitlines():
        if l.startswith('★'): return l.split()[1].split('/')[-1]
    raise SystemExit(f'{v} 没有 ★ main 包')

def cells(v, page, col):
    f = OFF / f'ws/products/{v}/row_segment/p{page:04d}.json'
    try: cols = json.load(open(f))['cells']['columns']
    except Exception: return None
    c = [x for x in cols if x['col'] == col]
    if not c: return None
    return [(k['kind'], round(k['y0']), round(k['y1']), 'manual' in (k.get('flags') or []), k.get('quad_page')) for k in c[0].get('cells', [])]

def run(cv, v, pages):
    r = sh([GJ[cv], 'pipeline', 'guji_default', v, '--from', 'border_detect', '--to', 'row_segment', '--pages', ','.join(map(str, pages)),
            '--no-prep', '--no-pack', '--force', '--allow-cv-mismatch', '--why', '离线删钉对照', '-w', '/tmp/off/ws'])
    return [l for l in r.stdout.splitlines() if '完成：row_segment' in l or '失败' in l][-2:]

def maxdiff(a, b):
    if a is None or b is None or len(a) != len(b): return None
    return max([max(abs(x[1] - y[1]), abs(x[2] - y[2])) for x, y in zip(a, b)] or [0])

def same(a, b, tol=6):
    if a is None or b is None: return a is None and b is None
    if len(a) != len(b): return False
    return all(x[0] == y[0] and abs(x[1] - y[1]) <= tol and abs(x[2] - y[2]) <= tol for x, y in zip(a, b))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('vols', nargs='+'); ap.add_argument('--cv', default='head'); ap.add_argument('--out', default='/tmp/pincheck.tsv')
    a = ap.parse_args()
    byvol, allitems = pins_by_vol()
    out = open(a.out, 'a', encoding='utf-8')
    for v in a.vols:
        pins = byvol.get(v)
        if not pins: print(v, '无钉'); continue
        pages = sorted({p for p, c, _ in pins})
        # 本机 yaml 用真的（12/13/14 有 vline_overrides）
        shutil.copy(Path.home() / f'.guji-data/main/988g89tszv/books/{v}.yaml', OFF / f'data/main/988g89tszv/books/{v}.yaml')
        shutil.rmtree(OFF / f'ws/products/{v}', ignore_errors=True)
        lab = main_label(v)
        sh(['/home/user/gjoff.sh', 'products', 'pack', 'fetch', v, '-w', '/tmp/off/ws', '--label', lab, '--to', '/tmp/off/ws/products'])
        # 带钉
        shutil.copy(ITEMS_CENTRAL, ITEMS_OFF)
        r1 = run(a.cv, v, pages)
        withp = {(p, c): cells(v, p, c) for p, c, _ in pins}
        # 去钉：去掉本册全部钉
        with open(ITEMS_OFF, 'w', encoding='utf-8') as f:
            for x in allitems:
                if x.get('anchor', {}).get('book') == v and x.get('status') == 'active': continue
                f.write(json.dumps(x, ensure_ascii=False, sort_keys=True) + '\n')
        r2 = run(a.cv, v, pages)
        nop = {(p, c): cells(v, p, c) for p, c, _ in pins}
        shutil.copy(ITEMS_CENTRAL, ITEMS_OFF)
        for (p, c), w in sorted(withp.items()):
            n = nop[(p, c)]
            md = maxdiff(w, n)
            row = f'{v}:{p}:{c}\t{a.cv}\t带钉 {len(w) if w is not None else None}\t去钉 {len(n) if n is not None else None}\t{"同" if same(w, n) else "不同"}\t最大边界差 {md}\t{lab}'
            os.makedirs(f'/tmp/pincheck/{a.cv}', exist_ok=True)
            json.dump({'with': w, 'nopin': n}, open(f'/tmp/pincheck/{a.cv}/{v}-{p}-{c}.json', 'w'))
            print(row); out.write(row + '\n')
        out.flush()
        shutil.rmtree(OFF / f'ws/products/{v}', ignore_errors=True)

main()
