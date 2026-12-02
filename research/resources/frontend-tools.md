# frontend-tools · 资源逐项调研

核查日期：2026-12-02。来源级文本研究；“可复用规则”为原创应用建议，不等于来源逐字规范；未安装、运行、观看动画或对照成品。每条保留官方入口或替代证据。权限和版本以实际使用时为准。

## penpot
来源：https://github.com/penpot/penpot  
证据：官方仓库  
用途：开源设计协作与原型  
可复用规则：先确认是否需要可编辑设计稿、组件系统和协作，再做原型及交接。  
限制：须有可用宿主、账号或部署；不把原型当生产代码。

## shadcn
来源：https://ui.shadcn.com/docs  
证据：官方文档  
用途：可复制并定制的 UI 组件  
可复用规则：选基础组件并统一主题变量，修改为项目所需的状态与层级。  
限制：核对底层组件和版本，避免默认皮肤。

## tailwind
来源：https://tailwindcss.com/docs  
证据：官方文档  
用途：工具类 CSS、主题与响应式  
可复用规则：统一设计 token 和断点；在现有版本上建立可复用模式。  
限制：v3/v4 不混用配置；无须为简单 CSS 重建项目。

## radix
来源：https://www.radix-ui.com/primitives/docs/overview/introduction  
证据：官方文档  
用途：无样式交互原语  
可复用规则：用于弹窗、菜单、选项卡等复杂语义，保留焦点和键盘行为。  
限制：样式与可用性仍需实测；已有同类原语则复用。

## lucide
来源：https://lucide.dev/guide/  
证据：官方文档  
用途：一致的线性图标  
可复用规则：统一尺寸、线宽和语义；纯图标操作提供可访问名称。  
限制：不为每个段落强加图标；核查当前图标名和许可。

## floating-ui
来源：https://floating-ui.com/docs/getting-started  
证据：官方文档  
用途：浮层定位与交互  
可复用规则：按需使用碰撞检测、翻转、偏移和自动更新，测试滚动与视口边界。  
限制：不是完整视觉组件库；焦点与语义仍要处理。

## sonner
来源：https://sonner.emilkowal.ski/  
证据：官方文档  
用途：React toast  
可复用规则：用于短暂的成功或轻量反馈；把持久错误留在相关表单。  
限制：避免频繁提示和依赖 toast 传达关键状态。

## dnd-kit
来源：https://dndkit.com/  
证据：官方文档  
用途：可扩展拖放及排序  
可复用规则：明确可拖区域、目标、移动预览、键盘替代与提交失败回退。  
限制：当前文档包含多框架新版接口，旧 @dnd-kit/core 代码需按版本查。

## recharts
来源：https://recharts.github.io/  
证据：官方文档  
用途：React 图表  
可复用规则：优先按数据关系选择图形，统一单位、轴、标签和异常值呈现。  
限制：文档已迁址 recharts.github.io；检查响应式、无障碍与版本。

## storybook
来源：https://storybook.js.org/docs  
证据：官方文档  
用途：组件隔离预览与测试  
可复用规则：为核心组件记录默认、空、加载、错误、长文本和交互状态。  
限制：小页面不必搭建整个 Storybook；复用已有项目。

## playwright
来源：https://playwright.dev/docs/intro  
证据：官方文档  
用途：浏览器交互和验收  
可复用规则：以实际页面为证据，验证尺寸、键盘、表单、截图与错误状态。  
限制：需有浏览器运行环境，截图不能证明所有功能。

## agent-browser
来源：https://github.com/vercel-labs/agent-browser  
证据：官方仓库  
用途：Agent 浏览器 CLI  
可复用规则：需要访问页面和交互证据时，使用已授权的浏览器会话。  
限制：不自动安装或操作敏感页面；现有浏览器可满足则不引入。

## retouche
来源：https://creatorstoolbox.com/products/retouche  
证据：间接来源/官方无法访问  
用途：React 开发期设计检查  
可复用规则：定位不一致的排版覆盖和嵌套圆角，修复源头 token。  
限制：官方主页抓取失败；兼容性依据第三方描述，实际安装前重新核查。

## affect-ui
来源：https://www.affectui.com/  
证据：官方首页  
用途：AI 产品、SaaS 组件及插画  
可复用规则：关注流式消息、生成状态、错误、空态与工具反馈等 AI 场景；从组件适配项目。  
限制：网站区分免费 MIT 项目与付费 Pro，具体许可另核。

## 21st-dev
来源：https://21st.dev/  
证据：官方首页  
用途：社区组件、主题和模板  
可复用规则：按具体组件任务检索，审查源码、依赖和交互状态后纳入设计系统。  
限制：免费入口不等于所有资源免费；不自动授权 MCP。
复核（2026-12-03）：同日复核官方 Magic MCP README；原 MCP 已迁移统一 21st MCP，独立记录见 design-stack.md#21st-mcp。视觉目录与 MCP 工具共享预算，优先已有组件或直接搜索；托管生成可能受订阅限制，开源代理不是全部免费服务。

## aceternity-ui
来源：https://ui.aceternity.com/  
证据：官方首页  
用途：动态落地页与组件  
可复用规则：以少量有主题意义的动态区块形成视觉重点，而非叠满页面。  
限制：React/Tailwind/Motion；收费模板和组件另查。

## magic-ui
来源：https://magicui.design/  
证据：官方首页  
用途：React 动画装饰和宣传页组件  
可复用规则：仅针对明确视觉目标选单个效果，避免干扰核心阅读。  
限制：免费组件与 Pro 模板区分；与其他组件库去重。
复核（2026-12-03）：官方 README、MIT LICENSE.md 及 animated-list.tsx 组件源码已取得（组件 blob 56028f0446caa9d320e63b5b4c7ed0ceea5a1093）。示例依赖 motion/react，通过定时逐项呈现与弹簧布局动效；不应把装饰示例当完整可用数据列表。单独检查真实数据、稳定 key、触屏、减少动效、静态呈现及性能；非必要不增依赖。Pro 模板费用与许可另核；未运行组件。

## react-bits
来源：https://reactbits.dev/  
证据：官方首页  
用途：可定制动画组件与背景  
可复用规则：只复制所需源文件，修改为项目视觉 token 和 reduced motion 规则。  
限制：核查 JS/TS、CSS/Tailwind 版本和单项依赖。
