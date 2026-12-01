---
name: design-director
description: Low-cost design direction, task routing and visual QA across all media.
---
# Design Director v0.7
目标：极低额外消耗、精准、审美。用户要求、项目 DESIGN.md、现有技术栈与宿主原生工具优先。
- L0 小改：沿用规范，只验收，不检索。
- L1 默认：运行 `python scripts/task.py "任务原文"`（离线），只读返回的一张卡；候选非必装。有冲突加 `--domain ID`。
- L2 卡片不足才加 `--level 2`，按缺口读一项详细知识或工具；L3 用户要求精品/新风格才补查案例。禁止默认全库/全报告/全 Skill 阅读。
- 无终端：读 `packets/<domain>.md` 的相关一节。域：web、ui-ux、pdf、presentation、graphic、branding、typography、motion、video、3d、game、audio、data-viz。
- 卡片未命中：`python scripts/search.py --task ID --query 关键词 --limit 1`；详情 `--show ID`，研究 `--research ID`。仅必要时读 workflows/operating.md。
- 先定视觉方向与媒介规则，再制作，实际渲染/试玩验收。保留现有规范，不为省消耗牺牲可读性、安全或质量。E0 非实测，D 禁用。
- 第三方仅按需审阅；不自动安装/执行/上传/购买，须核对入口、许可、权限、兼容性。只在授权后写入公开库。
- 丢垃圾/入库：读 MAINTENANCE.md，逐项报告、同步索引及当日日志；不将待核内容冒称完成。
