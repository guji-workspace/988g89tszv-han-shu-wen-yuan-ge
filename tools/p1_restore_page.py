#!/usr/bin/env python3
"""book-text 单页恢复（汉书01线 12-22）：把 <父提交> 里 <册>.char.json／cord.json 的第 <页> 页条目原样文本拼回当前文件，
并从 u_retired 里去掉该页各格的 u。用法（在 book-text 仓里跑）：p1_restore_page.py <册两位> <页> <父提交> [--dry]
只动这一页；其余文本逐字节不变。"""
import json, re, subprocess, sys
v, page, rev = sys.argv[1], int(sys.argv[2]), sys.argv[3]
dry = '--dry' in sys.argv
D = 'Book/s/z/v/988g89tszv/default'
def old_text(suf):
    return subprocess.run(['git', 'show', f'{rev}:{D}/{v}.{suf}.json'], capture_output=True, text=True, check=True).stdout
def block(text, p):
    m = re.search(r'\n    \{\n      "page": %d,\n' % p, text)
    if not m: return None
    s = m.start() + 1
    e = text.index('\n    }', s) + len('\n    }')
    return s, e
# char
oc = old_text('char'); cur = open(f'{D}/{v}.char.json', encoding='utf-8').read()
b = block(oc, page); assert b, '父提交里没有这页多行块'
newblk = oc[b[0]:b[1]]
NEWU = '--newu' in sys.argv          # 不复用旧 u（作废的号永不复用）：去掉恢复格的 u，交给 char_edits.py uid 重新发号
if NEWU: newblk = re.sub(r', "u": \d+', '', newblk)
old_page = [q for q in json.loads(oc)['pages'] if q['page'] == page][0]
us = {k['u'] for col in old_page['columns'] for k in col['cells']}
one = '    {"page": %d, "columns": []}' % page
assert cur.count(one) == 1, '当前文件里不是空页一行'
cur2 = cur.replace(one, newblk)
# u_retired 去掉这页 u
lines = cur2.split('\n'); out = []; n_rm = 0
if NEWU: lines = []
for ln in lines:
    m = re.match(r'^    \{"u": (\d+), "gone": true\},?$', ln)
    if m and int(m.group(1)) in us: n_rm += 1; continue
    out.append(ln)
cur2 = '\n'.join(out) if not NEWU else cur2
# 若 u_retired 最后一项被删，补掉结尾逗号问题
cur2 = re.sub(r',\n  \]', '\n  ]', cur2, count=1) if re.search(r',\n  \],\n  "pages"', cur2) else cur2
d2 = json.loads(cur2)
assert NEWU or not ({r['u'] for r in d2['u_retired']} & us), 'u_retired 里仍有这页 u'
# cord
oco = old_text('cord'); curo = open(f'{D}/{v}.cord.json', encoding='utf-8').read()
bo = block(oco, page); bc = block(curo, page); assert bo and bc
curo2 = curo[:bc[0]] + oco[bo[0]:bo[1]] + curo[bc[1]:]
json.loads(curo2)
cells = sum(len(c['cells']) for q in d2['pages'] if q['page'] == page for c in q['columns'])
total = sum(len(c['cells']) for q in d2['pages'] for c in q['columns'])
print(f'{v} p{page}: 恢复 {cells} 格（该页 u {len(us)} 个，从 u_retired 去掉 {n_rm}），总格 {total}')
if not dry:
    open(f'{D}/{v}.char.json', 'w', encoding='utf-8').write(cur2)
    open(f'{D}/{v}.cord.json', 'w', encoding='utf-8').write(curo2)
