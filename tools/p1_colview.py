#!/usr/bin/env python3
"""换包前后整列叠框图（汉书01线，12-22）。用法 p1_colview.py <册> <页> <列> <out.png> [--old 旧提交^ ] [--scale 3]
旧/新各取 book-text 的 NN.char.json／NN.cord.json（原图坐标 box=[x,y,w,h]），红＝换包前格框，蓝＝现 main 格框；打印两侧该列文本。"""
import sys, json, subprocess, argparse, yaml
from pathlib import Path
from PIL import Image, ImageDraw
ap = argparse.ArgumentParser(); ap.add_argument('vol'); ap.add_argument('page', type=int); ap.add_argument('col', type=int); ap.add_argument('out')
ap.add_argument('--old', required=True); ap.add_argument('--new', default='HEAD'); ap.add_argument('--scale', type=float, default=3); ap.add_argument('--focus', default=None, help='格号尾段如 21b，只裁该格上下各 380px')
a = ap.parse_args()
BT = '/home/user/book-text'; P = 'Book/s/z/v/988g89tszv/default'
def show(rev, f): return json.loads(subprocess.run(['git', '-C', BT, 'show', f'{rev}:{P}/{a.vol}.{f}.json'], capture_output=True, text=True, check=True).stdout)
def col_data(rev):
    ch = [p for p in show(rev, 'char')['pages'] if p['page'] == a.page][0]
    cd = [p for p in show(rev, 'cord')['pages'] if p['page'] == a.page][0]
    cols = [c for c in ch['columns'] if c['col'] == a.col]
    cells = cols[0]['cells'] if cols else []
    boxes = {c['a']: c['box'] for c in cd['cells']}
    cbox = [c['box'] for c in cd.get('columns', []) if c['col'] == a.col]
    return cells, boxes, cbox[0] if cbox else None
oc, ob, ocb = col_data(a.old); nc, nb, ncb = col_data(a.new)
for nm, cells in (('旧', oc), ('新', nc)): print(nm, ''.join(c['c'] for c in cells), [c['a'].split(':',2)[2] for c in cells])
cfg = yaml.safe_load(open(Path.home() / f'.guji-data/main/988g89tszv/books/{a.vol}.yaml'))
im = Image.open(Path('/home/user/988g89tszv-han-shu-wen-yuan-ge') / cfg['raw_dir'] / f'{a.page}.png').convert('RGB')
cb = ocb or ncb; x0, y0, w, h = cb
d = ImageDraw.Draw(im)
for cells, boxes, colr in ((oc, ob, (255, 0, 0)), (nc, nb, (0, 0, 255))):
    for c in cells:
        b = boxes.get(c['a'])
        if b: d.rectangle([b[0], b[1], b[0] + b[2], b[1] + b[3]], outline=colr, width=3)
yy0, yy1 = y0 - 20, y0 + h + 20
if a.focus:
    key = f'{a.page}:{a.col}:{a.focus}'; bb = ob.get(key) or nb.get(key)
    if bb: yy0, yy1 = int(bb[1]) - 380, int(bb[1] + bb[3]) + 380
crop = im.crop((x0 - 20, yy0, x0 + w + 20, yy1)); crop = crop.resize((int(crop.width * a.scale / 3), int(crop.height * a.scale / 3)))
crop.save(a.out); print(crop.size)
