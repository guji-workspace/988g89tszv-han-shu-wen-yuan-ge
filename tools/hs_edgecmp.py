#!/usr/bin/env python3
"""hs_edgecmp.py <册> <新包根>  候选页逐页逐列比 main(/tmp/pkmain) 与新包：格数变／首格上沿变／其他格变。"""
import json, sys, os
v, newroot = sys.argv[1:3]
cand = json.load(open('/home/user/edge_out/filtered.json'))[v]
def cols(root, p):
    f = f'{root}/{v}/row_segment/p{p:04d}.json'
    if not os.path.exists(f): return None
    return {c['col']: [(x['slot'], x.get('sub'), round(min(q[1] for q in x['quad_page'])), round(max(q[1] for q in x['quad_page']))) for x in c['cells']] for c in json.load(open(f))['cells']['columns']}
for p, side, h, d in cand:
    a = cols('/tmp/pkmain', p); b = cols(newroot, p)
    if a is None or b is None: print(v, p, side, '缺'); continue
    desc = []
    for c in sorted(a):
        A, B = a[c], b.get(c)
        if B is None: desc.append(f'{c}:无'); continue
        if len(A) != len(B): desc.append(f'{c}:格数{len(A)}→{len(B)}'); continue
        diff = [i for i, (x, y) in enumerate(zip(A, B)) if abs(x[2] - y[2]) > 4 or abs(x[3] - y[3]) > 4]
        if diff:
            tag = 'first' if diff == [0] else ('first+' + str(len(diff) - 1) if diff[0] == 0 else f'mid{len(diff)}')
            desc.append(f'{c}:{tag}')
    print(v, p, side[0], h, ' '.join(desc) or '无变')
