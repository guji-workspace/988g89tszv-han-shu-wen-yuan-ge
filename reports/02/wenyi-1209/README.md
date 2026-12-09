# 汉书02 文意两路盲读（2026-12-09）

对象：job23356 main 包里待审、候选在 己已巳／日曰 的 47 格（全是 hard_pair；`build_run.py` 出题，清单 /tmp 由待审单现算）。
- 路1 `out_otext.json`：只看上下文，手写逐条判断。路2 `out_otext2.json`：独立子代理只看上下文，互不见结论，禁止脚本填 conf。
- 规则（AI放行规则 第2节）：两路同字且各≥0.9 才放。结果 35 格过（已 26、己 4、曰 3、日 2，见 pass.json 的 hNN，对应 items.json 里的格号）；12 格不过：h02 h08 h14 h15 h21 h23 h24 h31 h35 h37 h38 h41（路2 把握 0.6–0.88，或路1 0.85），留网站待审。
- 下一步：过 release_gate、按 import_hanshu_pack 口径写缓存（只放本机，不推中心库），从 char_decide 局部重跑，round-check 后标 main。
