"""读线上待审：走 Worker pending-doc（别再打网站 /api/pending）。用法：from pending_doc import pending_doc; d=pending_doc('988g89tszv', 16)。
令牌从环境 GUJI_DATA_TOKEN_READ 取（先 eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)"），不打印。
无待审的章返回 {"found": false}，这里补成 cells=[]；Worker 不缓存，别在循环里反复读同一章。"""
import json, os, urllib.request, urllib.parse
def pending_doc(book, vol, src='汉书01线/pending_doc', timeout=60):
    q = urllib.parse.urlencode({'book': book, 'vol': vol})
    req = urllib.request.Request('https://data.open-guji.com/v1/web/pending-doc?' + q,
        headers={'Authorization': 'Bearer ' + os.environ['GUJI_DATA_TOKEN_READ'], 'x-guji-src': urllib.parse.quote(src, safe='/'), 'User-Agent': 'guji-hs01-script/1.0'})
    d = json.load(urllib.request.urlopen(req, timeout=timeout))
    if not d.get('found'):
        d.setdefault('cells', [])
    return d
