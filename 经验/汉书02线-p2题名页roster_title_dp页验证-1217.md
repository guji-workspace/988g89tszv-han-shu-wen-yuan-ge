# 汉书 p2 题名页 B 方案（roster_title_dp + roster_seal_despeckle:3）页验证（汉书02线，12-17 PST）
做法：`guji job submit --kind rerun --from row_segment --pages 2 --base main --no-base-check --params '{"row_segment":{"roster_title_dp":true,"roster_seal_despeckle":3}}' --change p2titledp`（不改书层，仅试验），再 `--kind roundcheck --pages 2 --rc-body` 对 main。
- 07（#28438/轮检 #28454）：p2 送审 25→26，admit→review 1，切没了 1/新切出 1，**无收益**。
- 21（#28445/轮检 #28455）：p2 送审 12→12，放行字变 2，格几何重切 11/13，**无收益**。
- 11（#28440）：p2 仅 1 格切分类，不再轮检。
- 12（#28443/轮检 #28462）：p2 送审 12→12，review→admit 6，但**人裁掉格 3**（人裁 8→4 绑定变），无净收益且违反人裁掉格=0，不落。
结论：这两册 p2 的 seg 瑕疵（印章遮挡 bleed）不是 B 方案能修的；05/28/29 已写书层的 B 方案不动。试验单的 params 书层复现不出，不落册。p2 题名页印章遮挡仍交 CV2（算法）。

## p2 印区格 seal_no_hold 页验证（CV2 建议，12-18 PST）
`--params '{"cut_gate":{"seal_no_hold":true}}' --from cell_shrink --pages 2`，轮检 --pages 2：
- 28（#28489/轮检 #28508）：p2 送审 27→15，review→admit 12，放行字变 0，人裁 1→1，gate 过 premain 过 → 可落。
- 21（#28492/#28509）：12→9，review→admit 3，放行字变 0，premain 3 列需看图。
- 02（#28494/#28503）：21→19，review→admit 2，放行字变 0，premain 过（02 落册归 GM3）。
- 05（#28487/#28507）：12→7，review→admit 3，但人裁绑不上 1 格（unanchored），人裁掉格≠0，先查再落。
- 29（#28490/#28502）：零变化。
落册前把行为写进书层：page_switches.jsonl 加 {"book":"28|21","step":"cut_gate","pages":[2],"set":{"seal_no_hold":true}}，册 yaml 声明 page_switches（已推库）；再用按页开关重放（#28518/#28520，不带 --params），保证书层可复现，用这批包轮检、落册。
