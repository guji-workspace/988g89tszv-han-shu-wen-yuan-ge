#!/usr/bin/env python3
"""旧包缺陷率（汉书01线 12-22）：对若干「包」按统一口径量五类缺陷，出一行 JSON/tsv。
用法（运行时 python，需 PYTHONPATH=/home/user/guji-manager）：
  p1_oldpack_defects.py <标签>=<包父目录>:<册> …   例  16old=/tmp/p16/16old:16 20new=/tmp/p16/20new:20
包父目录下要有 <册>/row_segment …（products pack fetch --to 的结果）。原图用书仓 data_full。
①列首尾截字 tail_overrun（P0 e≥0.4×格高、P1 ≥0.18）②卷首叶/题列一格多字（cover 页格高离群＋char_decide 一格多字）
③○→宋（align_ref 参考是○而定字不是○）④page_leak（整页0格、整列拒切）⑤common3 不在这里（要 seg check，另跑）。
另出 all_cut／wide_col／seam／t3／premain 作对照。只做候选计数，不判字。"""
import json, re, sys
from collections import Counter
from pathlib import Path
import yaml

sys.path.insert(0, '/home/user/guji-manager')
from guji_manager import seg_audit as SA, page_leak as PL

BOOK = Path('/home/user/988g89tszv-han-shu-wen-yuan-ge')
out = []
for spec in sys.argv[1:]:
    tag, rest = spec.split('=', 1)
    parent, vol = rest.rsplit(':', 1)
    products = Path(parent)
    res = SA.audit([vol], products, BOOK, scanners=("tail_overrun", "all_cut", "wide_col", "seam", "t3", "premain"))
    total = res['totals'].get(vol, 0)
    cnt = Counter((h.scanner, h.tier) for h in res['hits'])
    cols = {s: len({(h.page, h.col) for h in res['hits'] if h.scanner == s}) for s in ("tail_overrun", "all_cut", "wide_col", "seam", "t3", "premain")}
    cells = {s: len({(h.page, h.col, h.slot) for h in res['hits'] if h.scanner == s}) for s in cols}
    row = {'tag': tag, 'vol': vol, 'cells_total': total,
           'tail_P0_cols': len({(h.page, h.col) for h in res['hits'] if h.scanner == 'tail_overrun' and h.tier == 'P0'}),
           'tail_P0_cells': len({(h.page, h.col, h.slot) for h in res['hits'] if h.scanner == 'tail_overrun' and h.tier == 'P0'}),
           'tail_cols': cols['tail_overrun'], 'tail_cells': cells['tail_overrun'],
           'all_cut_cells': cells['all_cut'], 'wide_col_cols': cols['wide_col'], 'seam_pages': cols['seam'] and len({h.page for h in res['hits'] if h.scanner == 'seam'}),
           't3_cells': cells['t3'], 'premain_cols': cols['premain']}
    # ② 卷首叶/题列：封面页格高离群、一格多字
    ypath = Path.home() / f'.guji-data/main/988g89tszv/books/{vol}.yaml'
    cfg = yaml.safe_load(open(ypath))
    pk = cfg.get('page_kinds') or {}
    covers = set(int(p) for p in (pk.get('cover') or []))
    multi = 0; cover_cells = 0
    rs = products / vol / 'row_segment'
    cd = products / vol / 'char_decide'
    for f in sorted(cd.glob('p*.json')):
        pg = int(f.stem[1:])
        d = json.load(open(f))['char_decide']
        for c in d['columns']:
            for ch in c.get('chars', []):
                t = ch.get('char') or ''
                if len(re.findall(r'\[[^\]]*\]|.', t)) > 1 and not t.startswith('['):
                    multi += 1
            if pg in covers:
                cover_cells += len(c.get('chars', []))
    row['cover_pages'] = sorted(covers); row['cover_cells'] = cover_cells; row['multichar_cells'] = multi
    # ③ ○→宋
    circ = 0; ref_circ = 0
    for f in sorted((products / vol / 'align_ref').glob('p*.json')):
        pg = int(f.stem[1:])
        try:
            ar = json.load(open(f))['align_ref']['chars']
            cdj = json.load(open(cd / f.name))['char_decide']
        except Exception:
            continue
        got = {ch['id']: ch.get('char') for c in cdj['columns'] for ch in c.get('chars', [])}
        for a in ar:
            if a.get('align_char') == '○':
                ref_circ += 1
                if got.get(a['id']) not in (None, '○'):
                    circ += 1
    row['ref_circle'] = ref_circ; row['circle_changed'] = circ
    # ④ page_leak
    nb = {}
    for k, val in pk.items():
        if k == 'cover':
            for p in val: nb[str(p)] = 'cover'
        elif isinstance(val, (dict, list)):
            for p in val: nb[str(p)] = k
    r = PL.check_pack(products / vol, str(BOOK), ypath, nb)
    row['leak_block_pages'] = [x['页'] for x in r['block']]
    row['leak_warn'] = [(w['页'], w['格']) for w in r['warn']]
    row['leak_rejected_cols'] = [(x['页'], x['列']) for x in r['rejected_cols']]
    out.append(row)
    print(json.dumps(row, ensure_ascii=False), flush=True)
