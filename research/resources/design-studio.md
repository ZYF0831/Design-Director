# 独立设计工作室工具链 · 逐项调研（2026-12-03）

来源级静态研究；9 项新增、9 项复用原报告。许可证与工具实际运行分开，以下方法为本库原创提炼，不复制源码。

## google-design-md
名称：Google DESIGN.md format  
调研日期：2026-12-03（北京时间）  
来源：https://github.com/google-labs-code/design.md  
证据：README、docs/spec.md、LICENSE 正文；spec blob fd9ba1d140a789f1e82230b286e4b539cc2ce679  
类型与领域：reference；web ui-ux branding typography  
用途：跨 Agent 设计规范、结构化 token 与设计理由、版本差异及规范校验  
调研与可迁移规则：官方规范当前为 alpha：YAML token 定义精确值，Markdown 说明用途、层级和视觉理由；token 是规范值，允许引用、分组、组件规则。顶层字段避免重复定义。lint 检查结构、引用与部分对比度，diff 查版本变动；输出 JSON 可供 Agent 处理。与 Awesome DESIGN.md 案例库和 official-design-md 目录不同，本项是格式规范而非品牌样例。已有项目规范优先，缺口时读对应章节，不强制所有设计文件迁移。  
调用、成本、许可、安全与兼容：Apache-2.0 LICENSE 正文已核；CLI 需 Node 等环境，禁止未经授权执行 npx；alpha schema 随版本变动。静态 token 对比不能证明实际界面合规。未运行。  
初评：S，E0，质量分空；实际作品与运行待验证。

## astryx
名称：Astryx  
调研日期：2026-12-03（北京时间）  
来源：https://github.com/meta/astryx  
证据：README、packages/core/README.md、LICENSE 正文；README blob 8dbd1010e751f17398d4fdbb1139016669937900  
类型与领域：library；web ui-ux branding  
用途：明确采用 React 19+ 的新项目设计系统或组件主题参考  
调研与可迁移规则：Meta 的 Beta 设计系统，组件/主题 CSS 自定义属性及文档与 Agent CLI 联动；可组合内部部件，swizzle 可将组件源码交给项目维护。按功能读取单个组件文档，沿用现有 token；CLI init 会写 AGENTS.md/CLAUDE.md，不能无视既有约束。  
调用、成本、许可、安全与兼容：MIT；React 19+ 与版本配套；图表部分仍为 canary。已有 shadcn/Radix 项目不自动迁移，不重复安装多个组件系统；不自动运行 init 或覆盖指令。未运行。  
初评：A，E0，质量分空；实际作品与运行待验证。

## figma-context-mcp
名称：Framelink MCP for Figma  
调研日期：2026-12-03（北京时间）  
来源：https://github.com/GLips/Figma-Context-MCP  
证据：README、LICENSE 正文；README blob 9cdbf3d390182517966f54aa5033413f23aebc50  
类型与领域：tool；web ui-ux graphic  
用途：经授权读取指定 Figma 文件、frame 或 group 的布局及样式上下文  
调研与可迁移规则：第三方 MCP 通过 Figma API 缩减布局、样式信息给编码 Agent，使用 figma-developer-mcp；适合参考明确节点而非整份文件。先原生连接器或现有工具，按需取数据和素材；核对设计、实现状态和实际响应式截图，不能把简化元数据当视觉完全一致。  
调用、成本、许可、安全与兼容：MIT；需 Figma 访问 token 与相应文件权限，Node/MCP 环境和 API 限额待核；秘密仅环境变量，不入库。不要默认发送私密文件、安装 MCP 或授权；未检查完整服务器源码、未运行。  
初评：A，E0，质量分空；实际作品与运行待验证。

## excalidraw
名称：Excalidraw  
调研日期：2026-12-03（北京时间）  
来源：https://github.com/excalidraw/excalidraw  
证据：README、LICENSE 正文；README blob e2fc9d03d37e9e33e9dad8b735761541517c3d91  
类型与领域：tool；graphic data-viz ui-ux game  
用途：早期线框图、关卡路线、脑图、流程图与可编辑手绘白板  
调研与可迁移规则：无限画布，箭头绑定、形状、文字、Mermaid 转可编辑图、PNG/SVG 导出及 .excalidraw JSON。先画结构和关系，再处理样式；节点 ID、绑定、连线与方向明确。草图适合快速讨论，精确出版排版可改用 Diagram Design；不让装饰掩盖逻辑。  
调用、成本、许可、安全与兼容：MIT；编辑器与云端 Plus 服务分开；嵌入 SDK、协作和资产库各自确认许可与权限。不把手绘效果冒充人工绘制。未生成图或运行。  
初评：S，E0，质量分空；实际作品与运行待验证。

## leonardo
名称：Adobe Leonardo  
调研日期：2026-12-03（北京时间）  
来源：https://github.com/adobe/leonardo  
证据：README、packages/contrast-colors/README.md、LICENSE 正文；包文档 blob 21f31386083f829d1ada5f47f8c200a21ceed7a5  
类型与领域：library；web ui-ux graphic branding data-viz  
用途：按目标对比度生成自适应色阶、浅深主题与语义色  
调研与可迁移规则：先定背景、语义角色和目标对比度，再从颜色关键点生成自适应色阶；Theme、Color、BackgroundColor API 允许背景亮度变化后重新计算。RGB 离散与色域导致结果可能不能精确达到指定值；应验实际组合，而非任意色板两两都合规。  
调用、成本、许可、安全与兼容：Apache-2.0；固定项目色板或单次对比度检查优先现有工具 qa.py。需要动态主题才引入库；适用 WCAG 文本/非文本规则分别核查，渐变与半透明实际合成后测。未运行。  
初评：S，E0，质量分空；实际作品与运行待验证。

## tldraw
名称：tldraw SDK  
调研日期：2026-12-03（北京时间）  
来源：https://github.com/tldraw/tldraw  
证据：README、LICENSE.md 正文；许可 blob 346511b1cc5338abdca005a4c5cb49eec183f483  
类型与领域：library；web ui-ux graphic data-viz  
用途：需要自定义交互画布应用、节点工具、协作或画布 Agent 时参考  
调研与可迁移规则：React 无限画布 SDK，提供可扩展 shapes/tools/bindings、Editor API、同步与 Starter Kits；适合做画布应用，不仅是出一张草图。规划数据结构、交互与持久化，验证移动端与导出。  
调用、成本、许可、安全与兼容：SDK 默认许可仅允许开发环境，不允许生产部署；试用/商业或其他单独许可按实际协议，不能把 MIT Starter Kits 当 SDK 许可。默认不作生产候选；不规避 key、授权或水印。未运行。  
初评：B，E0，质量分空；实际作品与运行待验证。

## webgl-fluid
名称：WebGL Fluid Simulation  
调研日期：2026-12-03（北京时间）  
来源：https://github.com/PavelDoGreat/WebGL-Fluid-Simulation  
证据：README、script.js、LICENSE 正文；源码 blob d0db5af6bac342d9eb00205435d8b8997ebee815  
类型与领域：library；web motion graphic game 3d  
用途：有明确液体、烟雾或墨水流动视觉需求时参考 GPU 模拟与渲染  
调研与可迁移规则：WebGL 流体示例包含速度/染料场、输运、压力相关计算与指针注入，分别调整模拟和染料分辨率、消散、涡旋等以控制表现。借鉴流体速度与衰减作为动态语言；可预渲染用于二维资产，Unity 需按渲染管线另实现。  
调用、成本、许可、安全与兼容：MIT；示例包含推广/UI 与外部链接逻辑，不整体复制；只审阅所需模拟模块。GPU、移动端、低性能/减弱动效需实测，不能自动移植或宣称真实物理。未运行。  
初评：A，E0，质量分空；实际作品与运行待验证。

## roughjs
名称：Rough.js  
调研日期：2026-12-03（北京时间）  
来源：https://github.com/rough-stuff/rough  
证据：README、src/core.ts、LICENSE 正文；源码 blob 3c4d6cbb03488f62db69526e95fa4f1dee40bf6e  
类型与领域：library；graphic data-viz web game  
用途：程序化手绘线条、草图图标和可控纹理轮廓  
调研与可迁移规则：Canvas/SVG 原语、路径与填充；roughness、bowing、线条粗细、排线间距和 seed 等控制画风。先几何与语义，再加少量扰动；固定种子保持帧间及跨资产稳定。适合风格化草图，而非替代所有插画或水彩材质。  
调用、成本、许可、安全与兼容：MIT；原生 SVG 足够就不用额外库；高密度线条和噪点可能降低可读性。实际尺寸、导出和一致性待验证。未运行。  
初评：A，E0，质量分空；实际作品与运行待验证。

## rembg
名称：rembg  
调研日期：2026-12-03（北京时间）  
来源：https://github.com/danielgatis/rembg  
证据：README、LICENSE.txt 正文；README blob 3967403693ff11e146a68208ffd0fb2bccac32be  
类型与领域：tool；graphic game motion video  
用途：本地批量主体抠图、Alpha 边缘、视频抽帧后的透明资产处理  
调研与可迁移规则：支持单图/目录/流、mask 与多种模型；硬边默认、色溢用 decontaminate、软轮廓按需 matting/ViTMatte。先对照角色原稿小样确定模型及阈值，固定参数批处理；逐帧分割可能产生边缘闪烁，须检查发梢、围巾、披风、Alpha 连续性及实际播放。纯色背景优先低成本色键，失败再用分割。  
调用、成本、许可、安全与兼容：MIT 仅代码许可，各模型权重另核；README 现列 Python 3.11–3.13、CPU/GPU 后端，首次可能下载权重；有云端 API 可选项，默认仅本地且不自动外发或付费。不强制安装，不声称所有主体都能完美抠图。未运行。  
初评：S，E0，质量分空；实际作品与运行待验证。

