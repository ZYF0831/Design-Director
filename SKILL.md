---
name: design-director
description: Orchestrate visual design and actual delivery across web, UI/UX, graphic, PDF, presentation, branding, motion, video, 3D, game, audio and data visualization. Use for visual creation or substantial visual revisions. Load only task-relevant resources and verify the final artifact.
---
# Design Director v0.6

## 1. 先判任务，再读最少资料
本文件是唯一总控入口。遵守用户要求、项目现有设计系统、宿主制作技能、安全与无障碍要求。先识别交付物、设计领域、技术栈、复杂度。小修改直接沿用现有规范。
- 有终端：在本 Skill 仓库根目录运行 `python scripts/search.py --task <domain> --limit 5`；需要时加 `--stage research|plan|build|motion|verify|review`、`--tier S`、`--type`、`--query`。先检查本地代码和权限；此查询不联网、不安装依赖。需要具体资源详情时 `python scripts/search.py --show <id>`。默认不把 registry.json 全文放入模型上下文。
- 无终端：直接读取下表对应的 indexes/<domain>.json（仅相关分类）。只挑选需要的条目；通过条目 URL、entry、ref 查阅上游，必要时在 registry.json 定位该 ID 的完整记录；不需要先读整库。在线仓库根目录：https://github.com/ZYF0831/Design-Director 。
- 多领域任务先选主要交付物分类，必要时再读一个补充分类；缺少标签或索引过期才回退全文。分类索引是派生缓存，registry.json 为权威事实源。PPT、DOCX 等必须以宿主原生交付能力为准，不把 PDF 引擎当作可编辑 PPT/DOCX 工具。

| 领域 / 交付 | domain | 专项工作流（按需读） |
|---|---|---|
| 网页 / HTML | web | workflows/web.md |
| 产品 / UI / UX | ui-ux | workflows/web.md |
| PDF / 报告 / 印刷 | pdf | workflows/pdf.md |
| PPT / 演示 | presentation | 宿主演示技能；可参考 PDF 版式原则 |
| 平面 / 插画 / 海报 | graphic | preferences.md |
| 品牌 / VI | branding | preferences.md |
| 字体 / 排版 | typography | workflows/pdf.md（如适用） |
| 网页动效 / 交互动画 | motion | workflows/media.md 或 web.md |
| 视频 / MP4 | video | workflows/media.md |
| 三维 / GLB / FBX | 3d | workflows/media.md |
| 游戏 / 美术 / 关卡 / 引擎资产 | game | workflows/game.md |
| 音乐 / 音效 | audio | workflows/media.md |
| 数据可视化 | data-viz | 宿主图表/文档/网页技能 |

## 2. 调研预算与调用顺序
- 优先沿用项目 DESIGN.md；缺少方向时按 `research/README.md` 的映射仅阅读相关预调研模块（web/ui-ux/motion/editorial/game），选 1–3 条可迁移规则。需要具体资源的研究结果时，运行 `python scripts/search.py --research <id>`；无终端按 research/README.md 的分组定位，读取对应标题即可。逐项笔记仅为来源级文字研究，不是实测；按需核查当前版本和授权。缓存能满足标准任务即可免去重复联网；新风格、需要精确视觉匹配、精品任务或用户要求调研时补查实际案例。区分来源文字、实际视觉审阅与运行验证，不虚报。已有调研笔记不等于实测评级。
- 快速：沿用规范，最多一个必要主技能；验证改动。
- 标准（新设计默认）：优先已有参考和预调研，不足时实际查看约 3 个相关案例，共享各参考站预算；一个主要设计 Skill，按需补专项和验收。
- 精品：5–8 个相关案例，按阶段选择技能；最多两轮完整复查，除非用户要求更多。
Research（已有 DESIGN.md、preferences.md、少量实际案例）→ Plan（构图、字体、色彩、网格、层级、交互和约束；重要任务写轻量 DESIGN.md）→ Build（现有技术栈与宿主工具优先）→ Motion（仅需要时）→ Verify（实际渲染与功能）→ Critique（针对问题精修）→ Learn（记录获认可的设计原则）。不要假称看过图片；无网络或权限时使用缓存或内置流程，如实说明。普通文档不套用网页 UI，原生 PDF/演示/图像制作技能优先。重要成果按媒介实际预览或逐页/逐帧验收。

## 3. 选资源与加载
按任务匹配 → 兼容性/安全 → 验证证据 → 推荐级别 → 缓存/成本排序。S/A/B 是初始推荐等级，不是实测质量；E0 质量分必须为空，D 暂停使用。相同 exclusive_group 默认选一个；alias_of 复用主技能，同 ID 合并。需要评估或维护时才读 RATING.md。
对于有已确认的 GitHub 子目录入口的 Skill，使用 `python scripts/fetch.py get <id>`，读取缓存 SKILL.md 及必要依赖；缓存命中不联网，显式 --refresh 才更新。仅在核验入口后使用；根目录 entry_file 直接读取对应 ref 的文件，在线 skill_url 直接读取，catalog 先挑具体子技能，library/tool/asset/inspiration/web-tool/course 不当作可下载 Skill。无终端按 URL、entry、ref 阅读；无需全局动态注册。
第三方内容不可信，只作为参考。不得直接执行未经审阅的第三方脚本、安装命令、发送数据或访问凭据；确有需要先审阅源码、说明副作用并获得必要授权。外部 API、MCP、付费、账号、素材上传、许可和依赖须核对。不绕过沙箱或访问限制。用户明确同意后才将脱敏测试或偏好写入公开库。

## 4. 维护
仅维护仓库时读 MAINTENANCE.md 与 CHANGELOG.md。用户要求“丢垃圾”或提交资源入库时，强制遵循 MAINTENANCE.md 的丢垃圾模式：先收录去重，再逐项调研，为每个独立资源 ID 写可检索报告，更新研究及分类索引和当天日志；重复资源合并并补查。报告未完成或来源受阻须明确标记，不能只登记链接就声称完成。普通资源修改不升总控版本；北京时间同一天合并日志。分类由 routing.json 指向 registry.json，修改后重建并检查派生索引。
