# Apple HIG 审查专项（2026-12-03，北京时间）

## apple-hig-review
名称：Apple Design Skill（dickwu）  
来源：https://github.com/dickwu/apple-design-skill  
证据：README、SKILL.md、LICENSE、8个重点引用文件正文；SKILL blob 433da56a5683ca10e06f97d09d2caa3c861e1f1b；README blob 7ffea900a458b6a2c523d6a129573a5de77f8d59；hig-lookup.md 标注抓取日 2026-10-28，非本次直接向 Apple 官网核实。  
类型与领域：skill；web / ui-ux / graphic / typography / motion / game  
用途：Apple 平台或明确要求 HIG 的界面审查、跨平台可用性、原生交互与材质设计。  
现状与范围：第三方仓库当前自述 123 个 HIG 网页转换文件加 1 个手工整理的 Liquid Glass 指南，不是官方 128 页 PDF；仅覆盖所选 iOS/iPadOS/macOS 内容。读取 README、主 Skill、MIT LICENSE、cross-platform.md、code-audit.md、hig-lookup.md、accessibility.md、layout.md、typography.md、color.md、liquid-glass.md。其余参考文件、完整抓取脚本及 Apple 官网现行版本未逐项核对。  
可迁移方法：先界定系统、目标用户和输入方式，按实际界面挑引用规则；功能与无障碍问题先于视觉精修。以任务重要性排列内容；布局随可用尺寸调整，处理安全区、系统文字缩放及深浅主题；按语义定义颜色和状态，实际测量对比度，避免仅靠颜色表达状态。对触屏、鼠标、键盘分别验证。引用规则需附具体章节，代码问题给文件和行号，截图无法证明交互逻辑。检索匹配仅为线索，需看实现和实际呈现；未运行标为未验证。跨平台应将语义转译成框架现有组件，如 Flutter/RN 的文字缩放与安全区，Tauri/Electron 的 CSS token 和键盘焦点；iOS 目标尺寸不直接换算成所有平台强制 px。  
材质与视觉：将内容与操作导航层区别，透明材质服务层级，不把所有内容卡片都玻璃化；原生系统材质优先，非原生模糊只是近似，需验证背景对比、性能与减弱透明/动效替代。保持品牌风格，不把 HIG 等同于白底大圆角和苹果官网外观。  
游戏适用：游戏暂停、设置、菜单和可读性可借鉴；艺术化 HUD、关卡和叙事美术不能套用通用 App 模板。  
调用与替代：已有 emilkowalski/skills 中 apple-design 同名项，保留其原 ID；本库单独使用 apple-hig-review，仅明确 Apple/HIG 审查或专项问题调用。Vercel web-design-guidelines 用于通用网页代码规范，Impeccable 用于综合视觉精修，避免三套全审并发。本库 L0/L1 预算不变；完整专项审查才按范围加载多份引用。  
许可、安全、成本：非 Apple 官方 Skill；与 emilkowalski 的 apple-design 名称冲突，不同时安装。只按问题取重点引用，不默认全量8–12文件；Apple 专有规范不强制跨平台。项目代码 MIT，HIG 原文不在 MIT 许可范围；不复制原文或自动执行抓取脚本。 原项目 MIT LICENSE 已读；引用 HIG 原文版权归 Apple，使用原链接与原创摘要，不将其全文转存。脚本刷新涉及大量请求，仅显式授权后考虑。安装兼容性由上游 README 声明，未安装或测试。  
评级：S 专项初评，E0，实测分空。需要真实界面、代码与实际交互逐项复核，不承诺自动符合 App Store 审查。

