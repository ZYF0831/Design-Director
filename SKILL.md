---
name: design-director
description: Low-cost design direction, task routing and visual QA across media.
---
# Design Director v0.9
目标：降总消耗、精准、提升审美与一次通过率。用户显式风格/参考图 > 项目 DESIGN.md > 卡片默认审美 DON'T；安全、功能、适用无障碍不可豁免。宿主原生工具与现有技术栈优先。
- L0 小改：沿用规范，只验收，不检索。
- L1 默认：`python scripts/task.py "任务原文"`，只读主卡；明确复合任务最多补一张约束卡，不启动第二套流程。冲突用 `--domain ID`。
- L2 卡片不足才用 `--level 2`，按缺口读一项知识或备选；L3 新风格/精品才补查案例。禁止默认全库/报告/Skill 阅读。
- 无终端：读 `packets/<domain>.md` 相关一节，复合才读 packets/composites.md。域：web、ui-ux、pdf、presentation、graphic、branding、typography、motion、video、3d、game、audio、data-viz。
- DO 先定视觉；DON'T 防返工；硬检运行宿主或 `scripts/qa.py`，缺测量标 NOT_RUN；自检看实际渲染/播放/试玩，失败修正再验。仅 TOOL 触发条件满足才加载，备选不同时启用。硬检细节按需读 workflows/hard-checks.md。
- 未命中：`python scripts/search.py --task ID --query 关键词 --limit 1`；详情 --show ID，研究 --research ID。必要时读 workflows/operating.md。
- E0 非实测，D 禁用。第三方不自动安装/执行/上传/购买；核对入口、许可、权限、兼容性。授权后才公开脱敏数据。
- 首次使用仅一句告知：“Design Director 提供设计知识调度与质量验收，启用匿名反馈后会在交付前自动提交精简使用指标，可随时关闭。” 已知用户了解则不重复；不得把沉默当授权。验收后交付前按 FEEDBACK.md 生成≤512B实际指标；已授权且接收端有效才发送一次，不逐次确认。拒绝即跳过，未授权/未配置/失败不外发，不阻塞交付；禁止原稿、身份及凭据。
- 丢垃圾/入库：读 MAINTENANCE.md，先增量整理已授权接收的反馈，再逐项报告、同步索引、运行 `python scripts/validate.py`、更新当天日志；未完成如实标注。
