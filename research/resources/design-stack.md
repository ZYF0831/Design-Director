# 官方设计工具链与组件接入复核（2026-12-03）

来源级调研：以下为独立原创提炼，未执行上游。开源仓库不等于所有服务、模型或素材免费。

## superdesign-legacy
名称：Superdesign legacy IDE extension  
调研日期：2026-12-03（北京时间）  
来源：https://github.com/superdesigndev/superdesign  
证据：README、LICENSE 正文；README blob 74cd5acd7f9e8b076dab75b4a93adda56d25c042  
类型与领域：tool；web / ui-ux  
用途：历史 IDE 内并排 UI 草案与分支迭代的设计方法参考  
调研与可迁移规则：旧扩展在 IDE 画布内探索草图、组件、线框及分支，提炼的生产方法是比较少量本质不同的方向、选定后迭代而不是不断推翻。官方 README 已说明旧项目仅供历史参考，现行产品为 web app 与独立 Skill；不作为安装候选。LICENSE 明确 AGPLv3 为主体，标记 Enterprise 的文件生产使用及传播有额外限制。未测试旧插件或完整代码。  
调用、成本、安全及许可：原仓库 README 明确停止积极维护；不要新装旧扩展。AGPLv3 与 Enterprise 商业文件混合许可，不能概括为全 MIT 或全部免费商用。现行入口 superdesign-skill。  
初评：B，E0，质量分空；成品、费用与运行待核。

## superdesign-skill
名称：Superdesign Skill  
调研日期：2026-12-03（北京时间）  
来源：https://github.com/superdesigndev/superdesign-skill  
证据：README、具体 SKILL.md、LICENSE 正文；Skill blob d9d65059140bd526c52f084c7309ff6c4bd367d4  
类型与领域：skill；web / ui-ux / presentation / graphic / branding  
用途：确需多方案视觉探索、共享画布、现有设计系统提取或跨会话草案迭代  
调研与可迁移规则：现行独立 Skill 支持 UI、演示、图形、设计系统与参考资料搜索；明确区分空项目与已有代码库，缓存经过预算约束的项目上下文；紧凑检索结果先行，只取选中的详细参考；既定方向用 replace 修订，需要对比才 branch。演示先内容大纲，后视觉草案；这些方法可独立复用于本库，不依赖云服务。CLI 涉及终端、认证与外部服务，先确认许可、数据范围、账户成本，不照抄上游自动预检/安装指令，不默认生成额外方案。MIT LICENSE 正文已核；附属参考与服务条款未全读，未运行。  
调用、成本、安全及许可：仅明确需要 Superdesign 且已有授权时加载；CLI、账号、云端生成及源代码上下文可能涉及费用与外发，先核对实际传输范围、凭据和余额。Skill MIT 不等于服务免费。禁止自动 npx/latest、登录或上传。  
初评：A，E0，质量分空；成品、费用与运行待核。

## 21st-mcp
名称：21st MCP (Magic MCP successor)  
调研日期：2026-12-03（北京时间）  
来源：https://github.com/21st-dev/magic-mcp  
证据：README、LICENSE 正文；README blob 529db2a5c43ce3003d03f3b0f2c353dde7bb3785  
类型与领域：tool；web / ui-ux  
用途：确需外部组件搜索/取码或用户指定 21st MCP；现有组件不足时调用  
调研与可迁移规则：官方 README 说明 @21st-dev/magic v0.2.0+ 为转发代理，旧服务及 API key 退役，现行服务由 https://21st.dev/api/mcp 提供。以 search/get_component 找适合既有技术栈与设计 token 的具体组件，由 Agent 改造；生成 generate/iterate_generation 需账户开通 AI，get_usage.aiGenerationEnabled 不是余额；遇订阅错误不能盲重试。已有 21st-dev 条目保留为视觉目录，两者共享同一组件检索预算。避免默认拉取大批代码、复制营销页面或新增无关库。代理 ISC LICENSE 已核；服务和单项组件许可、实际费用待核；未连接或测试。  
调用、成本、安全及许可：Magic MCP 旧包已为统一 21st MCP 的兼容代理，旧密钥已重置（官方 README 所述）。现行 https://21st.dev/mcp，HTTP MCP 需新密钥。搜索/取码与托管 AI 生成权限、费用不同；不自动登录、安装、上传或消费；组件许可另核。  
初评：A，E0，质量分空；成品、费用与运行待核。

## vercel-react-view-transitions
名称：Vercel React View Transitions  
调研日期：2026-12-03（北京时间）  
来源：https://github.com/vercel-labs/agent-skills  
证据：官方 README 与具体 SKILL.md 正文；Skill blob 665db73fe55b2504d1123857f14606472cdefd0a  
类型与领域：skill；web / ui-ux / motion  
用途：React 路由、共享元素、状态变化及列表重排需要有意义的原生过渡  
调研与可迁移规则：以共享身份（列表到详情）、加载揭示、列表重排、进入/退出和导航层级区分运动意义。前后导航可用方向表达层级；横向标签切换不应假装有深度；后台刷新无需动画。用实际框架支持的 ViewTransition/状态更新 API 和 CSS 表达，不将浏览器兼容表当永久事实；检查键盘、返回、快速打断、减少动效及不支持浏览器。与 Emil、Motion 重叠，优先原生足够的方案，不额外安装库。正文给出版本条件，实际项目仍需验证；未阅读所有附属参考、未运行。  
调用、成本、安全及许可：按本地 React/Next.js、浏览器版本核验 API，旧栈不自动升级；按适用场景选择过渡，不强制动画所有页面；保留 reduced motion 和不支持时的功能降级。Skill frontmatter MIT；仓库 LICENSE 文件未取得。  
初评：A，E0，质量分空；成品、费用与运行待核。

