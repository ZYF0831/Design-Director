# 界面精修、滚动穿行与 Stitch 专项调研（2026-12-02）

来源级静态核查；集合只登记父目录，不把未读子项冒称已完成。未执行上游。

## jakub-interface-skills
名称：Jakub Krehel Interface Skills  
调研日期：2026-12-02  
来源：https://github.com/jakubkrehel/skills  
证据：README、better-interface/SKILL.md、better-ui/SKILL.md、LICENSE 正文  
类型与领域：catalog；web / ui-ux / motion / typography  
核心用途：界面精修、光学对齐、组件状态、分领域可用性审查；按缺口选 better-ui 等子技能  
调研发现、调用条件与边界：上游目录列出 UI、动效、字体、色彩、无障碍、布局、文案等技能及跨域审查。已逐读 better-interface（blob 64095eb409214878d78b809d14ac67e01b3556d3）和 better-ui（b8bcea2a025607627c987f5db8c975178d3f5ab4），未逐读其他目录子项。better-interface 按可用性优先、证据及影响排序，合并同一 token/组件引发的重复问题；完整审查依赖七个专项，不能以只读总控冒充全审。better-ui 给出同心圆角与光学对齐、结构边框与层次阴影、触屏 hover、图标笔画等具体规则；同心且等距时外圆角=内圆角+间距+边框，非普适固定数值。可迁移：先功能、再精修；一次定位根因，批量修复。已有 make-interfaces-feel-better、oklch-skill 和 Emil 等资源，保留原入口不重复启用。MIT LICENSE 正文已核；afk/upskill 等存在自主修改或读取历史的范围问题，须显式授权；禁止默认全装。未运行；其他子项和附属文件待核。  
推荐评级：A；E0，实测分空。

## scroll-world
名称：Scroll World  
调研日期：2026-12-02  
来源：https://github.com/oso95/scroll-world  
证据：README、skills/scroll-world/SKILL.md、LICENSE 正文；blob b4c97cdb7a63d993d45adf87c30cb49eea59a854  
类型与领域：skill；web / motion / video / 3d  
核心用途：明确需要滚动驱动的连续镜头穿越、预渲染场景串联与沉浸式落地页  
调研发现、调用条件与边界：上游使用预渲染视频的滚动时间映射，而非必须实时3D。普通穿行用连续镜头；微缩世界可用场景进入片段及连接片段，N 段场景与 N-1 段连接只是该架构的一个选择。最关键是用前片段真实末帧作为下一片段起始参考，检查相邻接缝是否跳变；同一世界保持美术、光照、尺度与镜头运动方向一致。视频编码按浏览器可定位性与文件大小权衡，真实手机上试滚动、首屏、解码、掉帧，保留静态内容与减弱动效。原上游默认 Monid 按片段收费，Higgsfield 积分为备选，作者给出的六场景1080p约27美元仅历史估算，不承诺当前价格；静图也有费用，依赖 CLI、FFmpeg/ffprobe，可能用图像工具。用户已有 Flow 可参考同一镜头接缝思想，但功能兼容与接缝必须验证，不声称可直接替代。与 scrolltide、scroll-shaders 区分：视频穿行 vs 其他滚动叙事/实时着色。MIT LICENSE 已核；生成服务条款、媒体版权和依赖另核，不自动花费或发送素材。未执行。  
推荐评级：A；E0，实测分空。

## stitch-skills
名称：Google Stitch Design Skills  
调研日期：2026-12-02  
来源：https://github.com/google-labs-code/stitch-skills  
证据：README、generate-design/SKILL.md、extract-design-md/SKILL.md、LICENSE 正文  
类型与领域：catalog；web / ui-ux / branding / typography  
核心用途：已有 Stitch 环境且明确需要 UI 生成、变体、设计系统同步，或按需提取现有网页 DESIGN.md  
调研发现、调用条件与边界：官方 README 描述设计、构建、工具三组，当前正文称16项；目录规模随版本变化，不计作本库独立条目。已逐读 plugins/stitch-design/skills/generate-design/SKILL.md（blob f434ad1bf052508d9668508e12250377166fe7d0）与 extract-design-md/SKILL.md（bce30aee446e314a43dbd8393dbfe2120fd57076）。前者先解析项目设计系统，再用页面用途、结构和组件层级表达生成意图，避免重复覆盖项目色彩字体 token；编辑可明确目标组件和差量。后者可直接从源码样式、主题、组件提取色彩语义、字体、间距、布局，源码模式无需构建；URL 模式需 Puppeteer/浏览器，静态提取不能冒充实际视觉审阅。复用：先现有项目规范、再页面结构、最后变体及真实预览。与 extract-design-system、awesome-design-md 重叠，优先已有本地路径；Stitch 云端能力仅明确使用时加载。README 要求 Stitch MCP 与认证，API key 保存在用户环境而非仓库，不能未经授权上传源码、建立云项目或批量生成。Apache-2.0 LICENSE 正文已核；服务额度、附属技能、依赖待核。未运行；其余子项未逐读。  
推荐评级：A；E0，实测分空。

