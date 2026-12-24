#!/usr/bin/env python3
"""固定行逐格对书文（只读）：每卷卷首署名等固定文字行，找出错位、□、缺格。
用法：fixed_line_check.py <book-text 书目录(default)> --line "唐正議大夫行祕書少監琅邪縣開國子顏師古注" [--pages 8] [--min-hit 6] [--tsv out.tsv]
做法：每册前 N 页每一列，按格号 n（地址最后一段，去 a/b）取字，与固定行第 i 个字（i=n-shift）比，
取命中最多的列和 shift；shift=0 且全对＝ok。异体视为同字（祕秘、顏顔等，可用 --same 追加 'ab,cd'）。
输出：册 页 列 状态 shift 命中 □数 缺格数 现行文字 应是；末行汇总。"""
import argparse, glob, json, os, re, sys
SAME = ['祕秘', '顏顔', '邪衺', '琅瑯', '國国', '開开']
def build_same(extra):
    m = {}
    for g in SAME + (extra or []):
        for c in g: m[c] = g[0]
    return m
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('dir'); ap.add_argument('--line', required=True)
    ap.add_argument('--pages', type=int, default=40); ap.add_argument('--min-hit', type=int, default=5)
    ap.add_argument('--same', default=''); ap.add_argument('--tsv')
    ap.add_argument('--max-shift', type=int, default=3)
    a = ap.parse_args()
    same = build_same([x for x in a.same.split(',') if x]); N = lambda c: same.get(c, c)
    L = [N(c) for c in a.line]; out = []; tot = dict(ok=0, bad=0, nofound=0)
    for f in sorted(glob.glob(os.path.join(a.dir, '[0-9][0-9].char.json'))):
        vol = os.path.basename(f)[:2]
        d = json.load(open(f, encoding='utf-8')); found = 0
        for p in d['pages']:
            for col in p['columns']:
                cells = {}; pg = col_ = None
                for x in col['cells']:
                    m = re.match(r'(\d+):(\d+):(\d+)', x['a'])
                    if not m: continue
                    pg, col_, n = int(m.group(1)), int(m.group(2)), int(m.group(3))
                    cells.setdefault(n, x['c'])
                if len(cells) < len(L) // 2 or pg is None or pg > a.pages: continue
                best = (-1, 0)
                for t in range(-a.max_shift, a.max_shift + 1):
                    hit = sum(1 for i, ch in enumerate(L) if N(cells.get(i + 1 + t, '')) == ch)
                    if hit > best[0] or (hit == best[0] and abs(t) < abs(best[1])): best = (hit, t)
                if best[0] < a.min_hit: continue
                found += 1
                s = best[1]
                mx = max(cells)
                now = ''.join(cells.get(n, '·') for n in range(1, max(mx, len(L)) + 1))
                clean = [t for t in range(-a.max_shift, a.max_shift + 1)
                         if all(N(cells.get(i + 1 + t, '')) == L[i] for i in range(len(L)))]
                hit0 = sum(1 for i, ch in enumerate(L) if N(cells.get(i + 1, '')) == ch)
                lo = min(1, 1 + s); hi = max(len(L), len(L) + s)
                nsq = sum(1 for n in range(1, len(L) + 1 + max(s, 0)) if cells.get(n) == '□')
                miss = sum(1 for i in range(len(L)) if (i + 1 + s) not in cells)
                if clean == [0]: st, shift = 'ok', 0
                elif clean: st, shift = '整体平移%+d（字全对）' % clean[0], clean[0]
                else: st, shift = '有□/错字/缺格', s
                tot['ok' if st == 'ok' else 'bad'] += 1
                out.append((vol, pg, col_, st, shift, hit0, nsq, miss, now, a.line))
        if not found: out.append((vol, '', '', '未找到', '', '', '', '', '', '')); tot['nofound'] += 1
    lines = ['册\t页\t列\t状态\tshift\t按原位命中/%d\t□数(1-%d格内)\t缺格数\t现行文字(按格号 1.. 依次，·＝无格)\t应是' % (len(L), len(L))]
    lines += ['\t'.join(map(str, r)) for r in out]
    print('\n'.join(lines))
    print('汇总: ok %(ok)d, 异常 %(bad)d, 未找到 %(nofound)d' % tot, file=sys.stderr)
    if a.tsv: open(a.tsv, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
main()
