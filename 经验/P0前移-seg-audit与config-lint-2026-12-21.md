# P0-G／P0-H：首跑出口自检与配置体检进了 manager（汉书01线，12-20/21 PST）

用户 12-20 18:26 PST：「P0，P1都要开，而且这个一定要记到经验里，所有的修复都要永久性的生效。」任务书 ai-team `全书整理/二十四史/P0P1前移修复任务书-2026-12-20.md`。

- **seg audit**（manager `guji_manager/seg_audit.py`，`guji pipeline seg audit <册…> --products <包根>`）：列首尾截字、all_cut、wide_col、seam、T3、premain、cut-gate 一次扫完，出分档报告＋叠框图；P0 命中报「不建议标 main」，不硬拦；零命中与没扫分开写。后汉书 10 册 214 页 4 分 16 秒扫完，P0 27 条。
- **pending-stats --cq-dir**：切分类占比＝P-SEG＋P-MISS，另有「全册已跑」覆盖行，没扫的册点名、不当 0。阶段 A 报告模板在 guji-agent `plugins/guji/templates/stage-a-report/`。
- **config lint**（`guji config lint`）：L1 页开关行已入库但册配置没声明 `page_switches:`、L2 页型缺配套参数、L3 与下层同值键、L4 cv_version 低于组要求。汉书实测：L1 命中 07/11/26/29 四册（真漏声明）、L4 命中 01/02（钉 cv 0.10.x，组 @19 要 0.10.62）、L3 全 53 册（基础配置抄了组层 9 个键）。三国志 L1 命中 11 册里有刻意不声明的旧行，需三国志线写 `--allow`。
- **new-book check**（`guji start new-book check`）：组 ≥wenyuange@24、cv≥0.11.28、page_pins、借库、page_switches、lint 干净。汉书 03/36 实测都还钉 @19。
- 坑：manager 里不许直接 `import open_guji_cv`（守卫 tests/test_cv_surface.py），找 cv 仓根走 `_cv.cv_repo()`；新命令名要同步 tests/test_command_registry.py 的快照与 steps.py 的 STEPS／PUBLIC。
- 待办（P1，复盘线统一）：汉书 07/11/26/29 补声明 page_switches（会让相应步骤指纹变，随整册重跑）；基础配置里与组同值的键清掉；01/02 升 cv。
- 验证记录：ai-team `全书整理/二十四史/P0验证记录.md`。
