# 同行资源整编 · 逐项研究报告

日期：2026-12-02。引用上游目录与独立技能，不镜像原始文件。证据为公开文本/检索摘要，未安装、运行、完整许可证审计或视觉测试；目录子项不计入本库独立收录或调研数量。

## podo-design-agent-skills
名称：Design Skills for Agents  
调研日期：2026-12-02  
来源：https://github.com/podo/design-agent-skills/blob/main/skills/design-catalogue/SKILL.md  
证据与状态：部分核查；官方设计目录 SKILL 文本；未运行。  
资源类型与设计领域：catalog；web / ui-ux / graphic / branding / presentation / pdf / data-viz  
核心用途及能力：按设计需求从分类目录找到具体上游技能；包括平面、演示、内容及交互。  
调研发现与推荐调用：将其分类目录当候选发现层，用本库调度规则筛选，不递归调用另一套总控。  
不适用与替代方案：与 designer-skills、现有 registry 有交叉；不要全局安装整套。  
成本、许可、安全与兼容性：入口与安装状态以具体子项为准；逐项查许可证及脚本。 成本未完整核查。  
推荐评级及理由：A；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## gptnius-skills-library
名称：Skills Library  
调研日期：2026-12-02  
来源：https://github.com/gptnius/skills-library  
证据与状态：部分核查；官方 README 正文；未运行。  
资源类型与设计领域：catalog；web / ui-ux / graphic / branding / motion / video / 3d / game / audio  
核心用途及能力：大型跨领域技能目录，追溯上游作者、隔离脚本及列出缺失资源。  
调研发现与推荐调用：按任务查 manifest、INDEX、ATTRIBUTION 与隔离记录，再定位原作者仓库。  
不适用与替代方案：不复用其安全评级作为本库实测结论；与本库、Podo 去重。  
成本、许可、安全与兼容性：目录自述其原创部分 MIT，子技能各自许可；禁止自动执行 bootstrap。 成本未完整核查。  
推荐评级及理由：A；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## owl-designer-skills
名称：Designer Skills Collection  
调研日期：2026-12-02  
来源：https://github.com/Owl-Listener/designer-skills/blob/main/INDEX.md  
证据与状态：部分核查；官方 INDEX 正文；未运行。  
资源类型与设计领域：catalog；ui-ux / graphic / branding / typography / motion / presentation / data-viz  
核心用途及能力：从用户研究到设计决策、视觉语言、设计系统、验证和交付的专业方法。  
调研发现与推荐调用：根据阶段挑选 design-brief、layout-grid、typography-scale、illustration-style、critique-composition 等专题；先核对具体入口。  
不适用与替代方案：替代通用审查时只选问题对应的一项，不全量加载；不是印刷排版引擎。  
成本、许可、安全与兼容性：插件与各子项许可、版本及实际入口按任务核查。 成本未完整核查。  
推荐评级及理由：S；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## oh-my-design
名称：Oh My Design  
调研日期：2026-12-02  
来源：https://github.com/kwakseongjae/oh-my-design  
证据与状态：部分核查；官方 README 与 CLI 文档摘要；未运行。  
资源类型与设计领域：catalog；web / ui-ux / branding / typography  
核心用途及能力：汇集设计规范及工作流，强调 CJK 网页设计、字体与品牌一致性。  
调研发现与推荐调用：需要东亚产品视觉参考时按品牌/媒介查一个 DESIGN.md；已有项目规范优先。  
不适用与替代方案：与 Refero、awesome-design-md 重叠，按语境择一，不同时施加多个品牌规范。  
成本、许可、安全与兼容性：上游介绍 MIT；具体参考、字体和外部生成服务另核，禁止默认批量安装或反馈上传。 成本未完整核查。  
推荐评级及理由：S；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## awesome-claude-design-skills
名称：Awesome Claude Design Skills  
调研日期：2026-12-02  
来源：https://github.com/zhuyansen/awesome-claude-design-skills  
证据与状态：部分核查；官方 README 检索摘要；未运行。  
资源类型与设计领域：catalog；web / ui-ux / graphic / branding  
核心用途及能力：设计技能发现目录，提供作者整理的安全分级和前端输出差异对比。  
调研发现与推荐调用：按功能检索候选，查看原作者实现及评估方法，再做本库独立验证。  
不适用与替代方案：外部安全标签和页面差异不等于安全证明或审美质量；与现有目录去重。  
成本、许可、安全与兼容性：上游及各资源的授权分别核查，不自动安装。 成本未完整核查。  
推荐评级及理由：A；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## awesome-design-md
名称：Awesome DESIGN.md  
调研日期：2026-12-02  
来源：https://github.com/VoltAgent/awesome-design-md  
证据与状态：部分核查；官方 README 检索摘要；未运行。  
资源类型与设计领域：catalog；web / ui-ux / branding / typography  
核心用途及能力：以 Markdown 描述知名网站视觉系统的参考库。  
调研发现与推荐调用：按品牌和用途取一个参考，提取颜色语义、字体、比例和组件规则，再写原创规范。  
不适用与替代方案：不是原品牌官方规范；与 Refero、Oh My Design 共享案例预算。  
成本、许可、安全与兼容性：核对单份参考及字体素材授权，不复制品牌标识或完整受限资源。 成本未完整核查。  
推荐评级及理由：S；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。
复核（2026-12-02）：官方 README 正文已读，真实网站分析形成 DESIGN.md 样例集合，非原品牌官方规范。选择一个相近案例，提炼比例、字体、色彩和组件语义，写原创规范；不复制品牌资产；子项及许可未逐一核查。  
证据：README.md blob dbaa687886f117cc665a08502ead71099af783ae；静态阅读，不升实测评级。

## official-design-md
名称：Official DESIGN.md  
调研日期：2026-12-02  
来源：https://github.com/VoltAgent/official-design-md  
证据与状态：部分核查；官方 README 检索摘要；未运行。  
资源类型与设计领域：catalog；web / ui-ux / branding  
核心用途及能力：汇总公司或项目自行发布的 DESIGN.md 入口。  
调研发现与推荐调用：需要有明确出处的原始规范时优先检查对应官方项目及版本，记录原始 URL。  
不适用与替代方案：和第三方提取规范区分；目录本身不保证条目仍有效。  
成本、许可、安全与兼容性：品牌、字体、代码和素材的使用许可各异；按原始来源核验。 成本未完整核查。  
推荐评级及理由：S；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## skillrouter
名称：SkillRouter  
调研日期：2026-12-02  
来源：https://github.com/mhingston/skillrouter  
证据与状态：部分核查；官方 README 检索摘要；未运行。  
资源类型与设计领域：tool；web / ui-ux / graphic / game  
核心用途及能力：通过 MCP 搜索本地 Skill 集合并按需加载匹配项。  
调研发现与推荐调用：当本库规模或多库检索需求增长时，先做离线查询准确率和输出长度对照；现有 search.py 优先。  
不适用与替代方案：不是设计技能；不为小规模目录强制引入服务、向量库或新依赖。  
成本、许可、安全与兼容性：MCP 权限、索引数据、依赖和外部模型费用需按实际配置核查。 成本未完整核查。  
推荐评级及理由：A；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## mengto-skills
名称：Meng To Skills  
调研日期：2026-12-02  
来源：https://github.com/MengTo/Skills  
证据与状态：部分核查；官方 README、游戏目录与截图索引摘要；未运行。  
资源类型与设计领域：catalog；web / ui-ux / graphic / motion / video / 3d / game  
核心用途及能力：包含网页动效、插画、三维、可玩游戏系统及开发验收方法，并有演示目录。  
调研发现与推荐调用：优先按任务浏览 SCREENSHOTS 与具体技能说明；游戏任务从 game-development 分类找，不把网页着色器直接用于 Unity。  
不适用与替代方案：与现有游戏及动效库重叠，按引擎和输出格式选择；截图不证明可运行。  
成本、许可、安全与兼容性：上游 README/子项许可、演示代码、生成服务和资产权限逐项核对；不执行脚本。 成本未完整核查。  
推荐评级及理由：S；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## owl-inclusive-design
名称：Inclusive Design Skills  
调研日期：2026-12-02  
来源：https://github.com/Owl-Listener/inclusive-design-skills  
证据与状态：部分核查；官方 README 摘要；未运行。  
资源类型与设计领域：catalog；ui-ux / web / game / pdf / presentation  
核心用途及能力：面向认知无障碍、包容性研究、适应性界面和容错流程。  
调研发现与推荐调用：在任务涉及复杂信息、错误反馈、辅助设置时选择具体主题；以真实用户任务和平台测试检验。  
不适用与替代方案：不代替 WCAG 或游戏无障碍专项检查；避免默认给所有用户增加同一限制。  
成本、许可、安全与兼容性：具体插件入口、许可和适用性待核验，不自动注册。 成本未完整核查。  
推荐评级及理由：A；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## ko-design-md
名称：Korean Design.md  
调研日期：2026-12-02  
来源：https://github.com/CaesiumY/ko-design-md  
证据与状态：部分核查；官方 README 与 PRD 摘要；未运行。  
资源类型与设计领域：catalog；web / ui-ux / branding / typography  
核心用途及能力：带出处的韩国品牌视觉规范参考。  
调研发现与推荐调用：面向东亚产品时对照文字密度、韩文排版和本地视觉表达；中文需重新测试字体与换行。  
不适用与替代方案：与 oh-my-design 重叠；仅在相应地区或审美方向时调用。  
成本、许可、安全与兼容性：原品牌资产及字体许可独立核对，禁止直接复制。 成本未完整核查。  
推荐评级及理由：A；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## ai-graphic-design
名称：AI Graphic Design Skill  
调研日期：2026-12-02  
来源：https://github.com/designrique/ai-graphic-design-skill  
证据与状态：部分核查；官方 README 摘要；未运行。  
资源类型与设计领域：skill；graphic / branding  
核心用途及能力：标志、品牌视觉、资产生成、矢量化及样机流程。  
调研发现与推荐调用：将品牌简报转成工具和资产路径，明确需要矢量还是位图，保留可编辑源稿。  
不适用与替代方案：与 Canvas Design 的艺术创作不同，偏品牌生产；不能保证生成图可无损矢量化。  
成本、许可、安全与兼容性：外部图像生成、付费、商标及素材权利需逐项确认；具体 Skill 正文待核。 成本未完整核查。  
推荐评级及理由：A；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## logo-designer
名称：Logo Designer  
调研日期：2026-12-02  
来源：https://github.com/neonwatty/logo-designer-skill/blob/main/skills/logo-designer/SKILL.md  
证据与状态：部分核查；具体 SKILL 页面摘要及 README；未运行。  
资源类型与设计领域：skill；branding / graphic  
核心用途及能力：探索、迭代 SVG 标志方案。  
调研发现与推荐调用：先定义品牌、用途及识别约束，比较少量有差异的形状/字标方案，再测试单色、小尺寸及导出。  
不适用与替代方案：不代替品牌研究或商标检索；Canvas Design 用于更广泛静态视觉。  
成本、许可、安全与兼容性：上游自述 MIT，字体、图形相似性与脚本需核对；未运行。 成本未完整核查。  
推荐评级及理由：S；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## lottiefiles-motion-design
名称：LottieFiles Motion Design  
调研日期：2026-12-02  
来源：https://github.com/LottieFiles/motion-design-skill/blob/main/skills/motion-design/SKILL.md  
证据与状态：部分核查；具体 SKILL 页面及 README 摘要；未运行。  
资源类型与设计领域：skill；motion / ui-ux / web / game  
核心用途及能力：与实现技术无关的时间、缓动、编排和动画原则。  
调研发现与推荐调用：在动画规划时先定义反馈与注意力、起止姿态、节奏和减少动效策略，再选引擎。  
不适用与替代方案：与 Emil 重叠，Emil 偏界面实现；游戏动作仍需实机手感测试。  
成本、许可、安全与兼容性：核查上游许可与附属说明；不自动安装，未播放或运行样例。 成本未完整核查。  
推荐评级及理由：S；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## algorithmic-art
名称：Anthropic Algorithmic Art  
调研日期：2026-12-02  
来源：https://github.com/anthropics/skills/blob/main/skills/algorithmic-art/SKILL.md  
证据与状态：部分核查；具体 SKILL 文本检索摘要；未运行。  
资源类型与设计领域：skill；graphic / motion / web / game  
核心用途及能力：使用 p5.js 生成具有种子随机性和参数探索的程序化艺术。  
调研发现与推荐调用：先定视觉概念、形状和分布规则，用可复现种子生成原创图案，按实际媒介检查输出。  
不适用与替代方案：Canvas Design 偏静态构图；不默认用于角色逐帧动画或 Unity 实时着色器。  
成本、许可、安全与兼容性：核验该子目录许可及模板依赖；CDN、脚本和导出需审核，不自动执行。 成本未完整核查。  
推荐评级及理由：S；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## theme-factory
名称：Anthropic Theme Factory  
调研日期：2026-12-02  
来源：https://github.com/anthropics/skills/blob/main/skills/theme-factory/SKILL.md  
证据与状态：部分核查；具体 SKILL 页面及官方清单摘要；未运行。  
资源类型与设计领域：skill；presentation / pdf / graphic / branding / web  
核心用途及能力：主题与视觉样式复用的技能入口。  
调研发现与推荐调用：在需要多个同系列交付物时，先统一色彩、字体和视觉语言，再应用于具体媒介。  
不适用与替代方案：与本库 DESIGN.md 重叠；项目已有主题优先，不以预设代替原创。  
成本、许可、安全与兼容性：本轮未完整读取主题集合；核查字体许可、具体模板与子目录许可。 成本未完整核查。  
推荐评级及理由：A；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。

## anthropic-pptx
名称：Anthropic PPTX  
调研日期：2026-12-02  
来源：https://github.com/anthropics/skills/blob/main/skills/pptx/SKILL.md  
证据与状态：部分核查；具体 SKILL 文本检索摘要；未运行。  
资源类型与设计领域：skill；presentation  
核心用途及能力：原生 PowerPoint 制作、主题控制与版式验收方法。  
调研发现与推荐调用：宿主原生演示技能优先；其他 Agent 按需求查阅上游，检查模板、字体替换、可编辑图表及逐页渲染。  
不适用与替代方案：Typst/WeasyPrint 适合 PDF，不代替 PPTX；Slidev 用于 HTML 演示。  
成本、许可、安全与兼容性：子目录许可证及工具依赖单独核验；不复制受限代码，不执行脚本；未生成测试文件。 成本未完整核查。  
推荐评级及理由：S；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。
复核（2026-12-03）：具体 SKILL.md（blob 6857031b6d9942039b9fe1871887910e8f5c5ff5）和 LICENSE.txt（Apache-2.0 正文）已读。新建可编辑 PPTX、模板编辑及提取各用适配路线；先确认页面尺寸，主题与内容语义可编辑；内容、文件结构、逐页渲染分开检查。利用模板时区分原模板已有问题与新回归。上游 preinstalled 依赖说明仅针对其环境，本地不能假定；无需默认安装或执行。未运行。

## slidev-skill
名称：Slidev  
调研日期：2026-12-02  
来源：https://github.com/slidevjs/slidev/blob/main/skills/slidev/SKILL.md  
证据与状态：部分核查；具体 SKILL 页面检索摘要；未运行。  
资源类型与设计领域：skill；presentation / web  
核心用途及能力：基于 Markdown/Node.js 的网页演示文稿开发入口。  
调研发现与推荐调用：适用于技术分享、代码展示与交互演示；先确认输出 HTML/PDF 还是原生可编辑 PPTX。  
不适用与替代方案：不作为原生 PPTX 替代；无需交互的普通文档可用宿主原生能力。  
成本、许可、安全与兼容性：核查主题和依赖许可、导出支持；现有 Node 环境优先，未运行。 成本未完整核查。  
推荐评级及理由：A；专项价值与现有缺口匹配；来源级初评，E0，实测分空。  
待验证项：当前上游完整入口与具体依赖/许可、实际任务成品、兼容性；目录下其他子项未逐项核验。
