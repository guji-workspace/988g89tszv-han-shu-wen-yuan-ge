# 汉书 21/28 p2 seal_no_hold（page_switches cut_gate p2）落册的 premain 记录（汉书02线，12-18 PST）
- 28：轮检 #28531 gate 过、premain 过；p2 送审 27→15（review→admit 12），放行字变 0，人裁 1→1；落册 land 改17 关1。
- 21：轮检 #28532 gate 过、**premain 命中 3 列**（p2:2 TALL 格10、p2:4 TALL 格10、p2:5 FEWER 5<6），这 3 列在新旧包里**格几何相同**（diff「变了的列 geom 0」，列几何没变 5 列均同旧 main），是旧 main 就有的；未画叠框图（data 站点 manifest 当时 522）。p2 送审 12→9（review→admit 3），放行字变 0，人裁 1→1；落册 land 改6 关4。
- 配置：page_switches.jsonl 加 28/21 的 cut_gate p2 seal_no_hold 行，册 yaml 声明 page_switches（已 db sync）；包用页开关重放（#28518/#28520，不带 --params），书层可复现。
- 05：轮检 #28554 gate 过、premain 过；p2 送审 12→7（review→admit 3、人裁重绑 +2），放行字变 0；人裁绑不上 1 格（unanchored）是旧问题（main #27985 绑丢 3 格，新包只丢 1 格，更好）；落册 land 改10 关3。anchor-fill 补不了 1 格（u 不在本页现行账）。
- 02（叠加包 cv0.11.29-c11-g-b1ed22-sealnohold-ps = 批D 包 job28499-a2 ＋ p2 seal_no_hold；轮检 #28566）：gate 过（回退 0、新页级错 0）、放行字变 0、admit→review 0、review→admit 2、人裁 109 不掉；列几何全册对 main(job27981-a2) 0 列变（批D 对 02 无几何变化，等于只落 p2 seal_no_hold 的 2 格）。premain 命中 3 列：02:9:3 TALL、02:109:2 TALL、02:144:7 TALL，几何与 main 完全相同、是旧 main 就有；12-10/12-11 已逐列看图记录：9:3 看图无害（大字标题列被夹注中位数衬高），109:2、144:7 是已交 CV2 的 bleed 列（见 经验/汉书02线-重跑复盘-12-11.md）。窗口 PST 06:00 后落册。
