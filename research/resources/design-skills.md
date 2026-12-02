# design-skills · 资源逐项调研

核查日期：2026-12-02。来源级文本研究；“可复用规则”为原创应用建议，不等于来源逐字规范；未安装、运行、观看动画或对照成品。每条保留官方入口或替代证据。权限和版本以实际使用时为准。

## ui-ux-pro-max
来源：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill  
证据：官方仓库  
用途：设计系统与产品 UI 规划  
可复用规则：先把受众、产品类别、交互密度和技术栈转成配色/字体/组件决策，再审查任务适配。  
限制：不要把推荐搭配当作固定模板；本库配置的 Skill 子目录还需核验。
复核（2026-12-02）：确认 `.claude/skills/ui-ux-pro-max/SKILL.md`。Python 检索设计系统，master/页面 overrides 与 token 输出；按受众/产品/技术栈检索，先关键可用性再查详细域。已有 DESIGN.md 优先，不全量加载数据表；脚本、许可及结果未实测。  
证据：具体 SKILL.md blob 64366d50b96911a3d9f29d898371fa4b29d28c3e；静态阅读，不升实测评级。

## taste
来源：https://github.com/Leonxlnx/taste-skill  
证据：官方仓库  
用途：创意网页艺术指导及参考图、浏览器检查  
可复用规则：先确定一个视觉主张，建立区别于默认模板的构图和视觉层级，制作后对照实际页面。  
限制：不自动调用图像或外部服务；确认实际 Skill 入口。
复核（2026-12-02）：确认 `skills/taste-skill/SKILL.md`，2.5.1。业务类别决定视觉方向，真实素材、统一边缘、具体文案、少量有目的高潮，浏览器检验。YAML 含 Stop hook 调用 Node gate.mjs；未经审阅不得启用。先借鉴规则，不强制一屏一段；依赖与许可待核。  
证据：具体 SKILL.md blob 7dc7a9fed097364515581a28ec45ef955620eede；静态阅读，不升实测评级。

## impeccable
来源：https://github.com/pbakaus/impeccable  
证据：官方仓库命令说明  
用途：设计审查与修订；项目上下文及精修命令  
可复用规则：先明确产品与设计上下文，按具体问题挑一个命令，不重复全页审查。  
限制：当前上游示例使用 /impeccable 子命令，旧独立路径和命令兼容性待核验。
复核（2026-12-02）：确认 `.agents/skills/impeccable/SKILL.md`，4.13.0。按说服/体验/操作/阅读决定视觉野心；后两者强调精确克制。真实渲染后批量修复；launcher 可能下载执行二进制，须审阅授权，不默认多套审查。  
证据：具体 SKILL.md blob 21ade0b11d8cef9f3bd03fcb8f02846e527a7a03；静态阅读，不升实测评级。

## emil
来源：https://github.com/emilkowalski/skills  
证据：官方仓库目录  
用途：界面工程、动效与交互技能集合  
可复用规则：优先按问题选具体技能：手势、性能、动效编排或极端数据测试；不全量加载。  
限制：旧 emil-design-eng 路径及入口未核实。
复核（2026-12-02）：确认 `skills/emil-design-eng/SKILL.md`。先判动效用途、缓动和速度，响应优先；弹簧适合可打断连续交互，弹窗起点靠近触发器，检查 hover、press、focus、触屏、重复输入。无需照搬上游初次对话响应；未运行。  
证据：具体 SKILL.md blob 5155a4bf33e99028645dbdad4c049a3d209b1f21；静态阅读，不升实测评级。

## canvas-design
来源：https://raw.githubusercontent.com/anthropics/skills/main/skills/canvas-design/SKILL.md  
证据：具体 SKILL 文本  
用途：原创静态视觉 PNG/PDF  
可复用规则：先提出视觉理念，再以构图、色彩、形状和空间表达，检查输出质量。  
限制：其偏视觉艺术，长篇文档须服从实际文字容量；不抄现有艺术作品。

## frontend-design
来源：https://raw.githubusercontent.com/anthropics/skills/main/skills/frontend-design/SKILL.md  
证据：具体 SKILL 文本  
用途：鲜明的前端视觉方向  
可复用规则：从具体产品、受众和用途出发作字体、配色和布局决策；避免模板化。  
限制：与 taste 默认择一；不要以差异化牺牲可用性。

## quieter
来源：https://github.com/pbakaus/impeccable  
证据：官方命令说明  
用途：降低过强视觉刺激  
可复用规则：降低非关键装饰、对比和运动强度，保留主要行动和信息层级。  
限制：同源 impeccable，按当前命令调用。

## distill
来源：https://github.com/pbakaus/impeccable  
证据：官方命令说明  
用途：精简不必要的复杂性  
可复用规则：围绕关键任务删除冗余信息、容器和操作，保留必要状态与内容。  
限制：不盲目删功能；复用 impeccable。

## critique
来源：https://github.com/pbakaus/impeccable  
证据：官方命令说明  
用途：UX 评审与可执行反馈  
可复用规则：对明确目标输出问题、影响、优先级及修改方案；修复后对照验证。  
限制：评审分数不是用户测试；同源 impeccable。

## polish
来源：https://github.com/pbakaus/impeccable  
证据：官方命令说明  
用途：上线前细节精修  
可复用规则：最后检查对齐、间距、文字、状态和小屏表现；只修具体问题。  
限制：不重复重做完整设计；同源 impeccable。

## web-design-guidelines
来源：https://github.com/vercel-labs/agent-skills  
证据：官方技能集合及精选目录  
用途：UI 规范审查  
可复用规则：核查交互语义、键盘、焦点、文本和响应式；实际执行测试而非仅阅读代码。  
限制：当前具体技能名与路径需核对。
复核（2026-12-03）：官方 Skill v1.1.0 与附属 references/command.md 正文已取得，blob 6e67f6e080d104973fe89a7903464c74d980edca / 3eb3a212b7b89493922ea418489d4c6f67ae8bd5。新入口 skills/web-design-guidelines/SKILL.md。内置固定规则快照，不必每次联网。按实际文件/行号定位语义控件、焦点、表单、动效、性能、i18n 问题；源码检查不等于实际视觉通过。避免对同一缺陷重复审查；原生控件优先。README 声明 MIT，仓库 LICENSE 未取得；未执行。

## prototype
来源：https://github.com/emilkowalski/skills  
证据：官方仓库目录  
用途：探索多个 UI 原型  
可复用规则：针对同一问题制作少数具有实质差异的方案，比较后定稿。  
限制：简单修改不需要多版本；确认当前子技能入口。

## ui-skills
来源：https://github.com/ibelick/ui-skills  
证据：官方仓库  
用途：设计工程技能集合  
可复用规则：只选择与当前缺口对应的子技能，如可访问性或界面质量。  
限制：目录不是单一可执行 Skill；先核验子路径。

## emil-design-eng
来源：https://github.com/emilkowalski/skills  
证据：同源仓库+精选目录  
用途：界面细节与动效  
可复用规则：按具体动画/交互问题复用 emil 当前技能。  
限制：旧入口名待核验，不能当另一独立引擎。

## make-interfaces-feel-better
来源：https://github.com/jakubkrehel/make-interfaces-feel-better  
证据：官方仓库  
用途：交互体验精修  
可复用规则：检查输入反馈、状态连续性、细小视觉跳变和操作摩擦。  
限制：先明确问题，避免堆动效。

## userinterface-wiki
来源：https://github.com/raphaelsalaja/userinterface-wiki  
证据：官方仓库  
用途：界面质量手册  
可复用规则：按实际问题查相关规则，再转成可验证的检查项。  
限制：手册不等于自动执行技能；具体条目须阅读。

## oklch-skill
来源：https://github.com/jakubkrehel/oklch-skill  
证据：官方仓库  
用途：OKLCH 色彩工作  
可复用规则：用感知亮度、色度和色相组织色阶，再测实际对比和色域。  
限制：不假设等亮度即满足对比度，印刷另校验。

## extract-design-system
来源：https://github.com/arvindrk/extract-design-system  
证据：官方仓库  
用途：从公开站点提取视觉变量  
可复用规则：提取色彩、字体、间距、圆角、阴影后按语义重新组织为自己的 token。  
限制：提取不代表原品牌官方规范；执行工具前审查，尊重网站权限。

## grill-me
来源：https://github.com/mattpocock/skills  
证据：官方仓库命令说明  
用途：重要设计决策访谈  
可复用规则：对难以逆转、含糊的设计选择逐项确认，形成可执行约束。  
限制：上游标明用户调用型，不默认发起长篇采访；普通任务直接处理。

## shadcn-skill
来源：https://ui.shadcn.com/docs/skills  
证据：官方具体技能文档  
用途：shadcn 项目组件与注册表指导  
可复用规则：先检查项目配置、已有组件和变体，再选用当前组件文档。  
限制：不升级技术栈或自动安装。

## typescript-advanced-types
来源：https://github.com/wshobson/agents  
证据：上游仓库级/子项未核  
用途：复杂 TypeScript 类型  
可复用规则：仅遇到泛型、类型推导等实际工程缺口时补充类型测试。  
限制：尚未定位该子技能当前文件；不作为审美入口。

## tailwind-design-system
来源：https://github.com/wshobson/agents  
证据：上游仓库级/子项未核  
用途：Tailwind 设计 token 与主题  
可复用规则：统一变量和响应式策略，避免散落任意值；遵循现有版本。  
限制：尚未定位当前子技能文件。

## vercel-react-best-practices
来源：https://github.com/vercel-labs/agent-skills  
证据：官方技能集合  
用途：React 性能与工程规范  
可复用规则：优先解决请求瀑布、重复渲染与不必要客户端代码，再检查真实性能。  
限制：按框架版本核验具体规则；非视觉风格来源。

## vercel-react-native-skills
来源：https://github.com/vercel-labs/agent-skills  
证据：官方集合现行名称  
用途：React Native/Expo 性能、布局、手势  
可复用规则：检查列表、键盘、安全区域、动画与设备差异。  
限制：上游当前列出 react-native-guidelines，原索引 ID 保留兼容；具体入口核验后调用。

## vercel-composition-patterns
来源：https://github.com/vercel-labs/agent-skills  
证据：上游仓库级/子项未核  
用途：React 可复用组件结构  
可复用规则：优先清晰组合和职责边界，避免布尔属性爆炸。  
限制：具体当前子技能入口待查，不能替代设计方向。

## apple-design
来源：https://github.com/emilkowalski/skills  
证据：官方仓库目录  
用途：Apple 流畅交互原则的 Web 转译  
可复用规则：保持直接操作、反馈与状态连续性；适配网页语义和平台惯例。  
限制：不是 Apple 官方规范本身，不照搬系统外观。

## animation-vocabulary
来源：https://github.com/emilkowalski/skills  
证据：官方仓库目录  
用途：描述动效意图  
可复用规则：明确起止状态、位移、缓动、时间关系及打断行为。  
限制：术语不是实测曲线；按任务选择。

## review-animations
来源：https://github.com/emilkowalski/skills  
证据：上游仓库+精选目录  
用途：审查已有动效  
可复用规则：检查入退场、打断、连续操作、性能和 reduced motion。  
限制：具体当前命令路径待核，必要时用现行动效性能/编排技能。
