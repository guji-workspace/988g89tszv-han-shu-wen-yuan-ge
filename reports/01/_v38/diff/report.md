# 前后对比 01

- A（前）：`/home/user/988g89tszv-han-shu-wen-yuan-ge/reports/01/_v38/_m`
- B（后）：`/home/user/988g89tszv-han-shu-wen-yuan-ge/reports/01/_v38/_c`
- 两边都有的页：201

| | 格 | 送审 | 人审率 | 机器放行 | 人裁 | 排除 |
|---|---|---|---|---|---|---|
| A | 28289 | 144 | 0.51% | 28142 | 3 | 0 |
| B | 28290 | 105 | 0.37% | 28146 | 37 | 2 |

**变了的列**：cells 10、text 19、state 13、geom 18（没变 1540）

**逐格**：admit→human 1、review→excluded 2、review→human 33、切没了 44、切没了·原是送审 5、放行字变 1、新切出 45、新切出·送审 1

「放行字变」是两边都放行、字不同的格：重跑最要看的风险，逐个看图。
列清单见 `columns.tsv`（送审格写成 [字]，□ 是没有拟定字）。
