# -*- coding: utf-8 -*-
"""汉书放行覆写（cv `steps/book_override.py` 钩子；零开关，随书仓版本管理）。

规则 variant_follow_ref（用户 12-30 15:45 PST 点选：「放，只限异体对且字同」，卡 cmsg_01NfFYz6MvuNSAWGa8NhLMey22EbMjzQPh6Br3sVBhcoaS）：
  待审原因＝variant_pair（异体对：库首位／机器字与整理本字互为异体）、且机器字＝整理本字的格，放行（字不变，仍是整理本字）。
  不碰：钩子本身已排除的人裁／人裁绑丢／AI 否决／人跳过／撤库／表格／开集；这里另外要求没有遮挡、没有专名疑点。
  只放同字（不换字）；机器字≠整理本字的异体对、hard_pair、near_form_guard 等一律留待审。
证据：每格 `evidence.book_override = {rule: variant_follow_ref, sha, note}`，可按它整批撤。
"""


def _align(ctx, page):
    """本页对位字 {格号: (字, 操作)}。cv 钩子传来的 `ref` 现在读不到（`book_override._opt_dump` 调了不存在的 ctx.optional_product），这里自己读 align_ref。"""
    try:
        pr = ctx.product("align_ref", page)
        d = pr.model_dump(mode="json") if hasattr(pr, "model_dump") else (pr or {})
    except Exception:
        return {}
    d = d.get("align_ref", d)
    return {c["id"]: (str(c["align_char"]), str(c.get("align_op") or "")) for c in (d.get("chars") or []) if c.get("align_char")}


def apply(ctx, page, candidates, info):
    out = {}
    amap = _align(ctx, page)
    for c in candidates:
        if c.get("reason") != "variant_pair":
            continue
        ch = c.get("char") or ""
        ref, op = amap.get(c["id"], (c.get("ref") or "", c.get("ref_op") or ""))
        if not ch or not ref or ch != ref:
            continue
        if op not in ("equal", "replace"):
            continue
        ev = c.get("evidence") or {}
        if ev.get("occluded") or ev.get("excluded"):
            continue
        ds = [d for d in (c.get("doubts") or []) if isinstance(d, str)]
        if any("专名" in d or "proper" in d or d in ("occluded", "excluded") for d in ds):
            continue
        out[c["id"]] = {"char": ch, "rule": "variant_follow_ref", "note": "异体对且机器字＝整理本字（用户 12-30 点选放行）"}
    return out
