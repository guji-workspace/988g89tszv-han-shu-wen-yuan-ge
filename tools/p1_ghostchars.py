#!/usr/bin/env python3
"""换包后书文里「包里没读出字（char_decide char 为空）却有字」的格（汉书01线 12-22，查 29 册 2:7 鯫櫟 类）。
用法：p1_ghostchars.py <册> <包目录/册> → tsv 行：册 格号 书文字 u 是否有反馈记录。
有反馈记录（中心库 rulings／events／decisions 里按格号或 u 能对上）的算人裁／AI 放行，标 fb=1，不算乱字。"""
import sys, json, glob, os
v, root = sys.argv[1:3]
TXT = f'/home/user/book-text/Book/s/z/v/988g89tszv/default/{v}.char.json'
FB = '/root/.guji-data/main/988g89tszv/feedback'
pk = {}
for f in glob.glob(f'{root}/char_decide/p*.json'):
    try:
        for c in json.load(open(f))['char_decide']['columns']:
            for x in c['chars']: pk[x['id'].split(':', 1)[1]] = x
    except Exception: pass
if not pk: sys.exit(f'{v}: 包里没有 char_decide')
d = json.load(open(TXT)); cells = []
def walk(o):
    if isinstance(o, dict):
        if 'a' in o and 'c' in o: cells.append(o)
        for x in o.values(): walk(x)
    elif isinstance(o, list):
        for x in o: walk(x)
walk(d)
cand = []
for o in cells:
    if o['c'] == '□' or o.get('lacuna'): continue
    p = pk.get(o['a'])
    if p is None or p.get('char') in (None, ''): cand.append(o)
if not cand: sys.exit(0)
fbk = set(); fbu = set()
for f in glob.glob(f'{FB}/*/*.jsonl'):
    for l in open(f, encoding='utf-8'):
        if ':' not in l: continue
        try: x = json.loads(l)
        except Exception: continue
        t = x.get('target') or {}; p = x.get('payload') or {}
        k = x.get('cell_key') or t.get('key') or p.get('cell')
        u = x.get('u') if x.get('u') is not None else p.get('u')
        bk = str(x.get('book') or t.get('book') or '').lstrip('0')
        if k and k.startswith(v + ':'): fbk.add(k)
        if isinstance(u, int) and bk == v.lstrip('0'): fbu.add(u)
for o in cand:
    fb = 1 if (f'{v}:{o["a"]}' in fbk or o.get('u') in fbu) else 0
    print(f'{v}\t{o["a"]}\t{o["c"]}\t{o.get("u")}\t{fb}', flush=True)
