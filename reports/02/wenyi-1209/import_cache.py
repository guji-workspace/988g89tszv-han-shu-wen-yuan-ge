"""汉书02 文意两路（2026-12-09）→ 本机文意缓存。只写本机 feedback/wenyi，不推中心库。
用法：python import_cache.py <产物包根/02> <feedback 根> [--dry]"""
import json, sys, collections
from pathlib import Path
from open_guji_cv.feedback import wenyi as W
from open_guji_cv.feedback import wenyi_refresh as R
PK, FB = Path(sys.argv[1]), Path(sys.argv[2]); DRY = "--dry" in sys.argv
HERE = Path(__file__).resolve().parent
AI = Path("/home/user/ai-team/domain/CV/CV3/文意判字-2026-11-30")
VOL, REG = "02", frozenset({"wenyi-o1", "wenyi-s1"})
M_O = "session:cv3-opus-1130"; PS_O = W.prompt_sha((AI / "run3/prompt.md").read_text(encoding="utf-8"))
M1, M2 = "session:wyg02-route1-1209", "session:wyg02-route2-1209"
BATCH, TS = "wenyi-20261209-wyg02", "2026-12-09T18:00:00Z"
items = {x["id"]: x for x in json.load(open(HERE / "items.json"))}
t1 = {x["id"]: x for x in json.load(open(HERE / "out_otext.json"))}; t2 = {x["id"]: x for x in json.load(open(HERE / "out_otext2.json"))}
passed = json.load(open(HERE / "pass.json"))
led = {}
for l in open(FB / "uid" / "02.jsonl", encoding="utf-8"):
    d = json.loads(l); led[d["page"]] = d
def ld(step, p):
    f = PK / step / f"p{p:04d}.json"
    d = json.load(open(f)); return d.get(step) or d
st = W.WenyiStore(FB, persist=not DRY); stat = collections.Counter()
for i in passed:
    it = items[i]; cell = it["cell"]; p = int(cell.split(":")[1]); u = (led.get(p) or {}).get("map", {}).get(cell)
    if u is None: stat["no_u"] += 1; print("no u", cell); continue
    ref, top = W.stable_maps(ld("align_ref", p), ld("glyph_match", p))
    l, r = W.context([ld("char_decide", p)["columns"]], cell, n=W.CTX_N, char_of=W.stable_char_of(ref, top))
    if (l, r) != (it["key_left"], it["key_right"]): stat["ctx_mismatch"] += 1; print("ctx mismatch", cell); continue
    a, b = t1[i], t2[i]
    ss = [W.sample(char=a["answer"], conf=a["conf"], model=M1, wenyi_ver="wenyi-o1", prompt_sha=PS_O, mode="text", why=a.get("why") or ""),
          W.sample(char=b["answer"], conf=b["conf"], model=M2, wenyi_ver="wenyi-o1", prompt_sha=PS_O, mode="text", why=b.get("why") or "")]
    state, ch, conf = R.settle(ss, it["fam"], it["group"] == "jys")
    why = (a.get("why") or b.get("why") or state)[:W.NOTE_LINE_MAX]
    st.put(vol=VOL, u=u, left=l, right=r, group=it["group"], cands=list(it["fam"]), samples=ss, state=state, char=ch, conf=conf, model=M_O,
           wenyi_ver="wenyi-o1", prompt_sha=PS_O, notes=W.ai_notes(why, detail="汉书02线12-09两路独立盲读（只看上下文），同字且各≥0.9"),
           cell=cell, machine_char=it["pack_char"], registered=REG, batch=BATCH, ts=TS)
    stat[state] += 1; print(cell, u, state, ch)
print(dict(stat))
