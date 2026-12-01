# 网页、UI 与在线参考专项

## 4. Recent.design 精选技能（按需调用）
registry.json 中 recent_design.skills 保存网站当前 25 项精选技能，按 stage 和 trigger 选择，不全量加载。优先选择适用的主技能：平面视觉 canvas-design；前端创意 frontend-design 或 taste 二选一；产品规范 ui-ux-pro-max；复杂配色 oklch-skill；动效按问题选择 emil 或 apple-design；验收按问题选择 critique、polish、distill、quieter、web-design-guidelines。无需每个阶段都调用第三方技能。
- alias_of 表示与既有技能同源；先读取已有缓存，并核实当前上游是否提供对应命令；不自动安装钩子。
- 已列入 resources 且有 path 的技能可调用下载器。未确认路径的技能先检查对应仓库的 README、技能目录和实际 SKILL.md；仅在确认之后补充 registry.json 的 resources 条目或直接按需读取，不盲目执行安装命令。UI Skills 等目录型项目应按实际任务挑选具体子技能。
- 遇到重复、迁移、路径失效或不可访问，优先已有同类技能，明确未加载的项目。禁止为核验整个目录而消耗当前设计任务预算。

## 7. 在线参考、字体与网页工具
使用 registry.json 中 type=inspiration、asset、web-tool 的条目，不调用 Skill 下载器。
- 新网页：Recent.design 与 curated-design 默认择一，动态首屏需要时选 motionsites；移动 UI 或微交互选 60fps-design。共享当前调研模式的案例预算，不为每个网站重复增加案例数。
- 字体：需要新字体才查 fontshare，验证字形、语言覆盖和授权，保持回退字体。不要把免费字体等同于任意再分发许可。
- 制作：已有 React 项目需要排版/圆角诊断时才考虑 retouche，先确认技术栈和安装授权；3D 交互可比较 spline 与本地 Blender/Three.js 路径，按交付物择一。
- MotionSites Studio、Spline、Curated、60fps 等外部服务/MCP 若涉及账号、付费、上传、安装或授权，先说明并获取必要授权。仅使用可访问内容，不绕过限制。所有案例用于提炼设计原则，非默认复制素材。
