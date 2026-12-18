# 汉书 21/28 p2 seal_no_hold（page_switches cut_gate p2）落册的 premain 记录（汉书02线，12-18 PST）
- 28：轮检 #28531 gate 过、premain 过；p2 送审 27→15（review→admit 12），放行字变 0，人裁 1→1；落册 land 改17 关1。
- 21：轮检 #28532 gate 过、**premain 命中 3 列**（p2:2 TALL 格10、p2:4 TALL 格10、p2:5 FEWER 5<6），这 3 列在新旧包里**格几何相同**（diff「变了的列 geom 0」，列几何没变 5 列均同旧 main），是旧 main 就有的；未画叠框图（data 站点 manifest 当时 522）。p2 送审 12→9（review→admit 3），放行字变 0，人裁 1→1；落册 land 改6 关4。
- 配置：page_switches.jsonl 加 28/21 的 cut_gate p2 seal_no_hold 行，册 yaml 声明 page_switches（已 db sync）；包用页开关重放（#28518/#28520，不带 --params），书层可复现。
