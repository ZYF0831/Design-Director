# 更新日志

总控版本：v0.9  
资源快照日期：2026-12-03（UTC+8）

## 2026-12-02
- 建立设计总控、资源索引、下载缓存脚本、评级体系及可视化目录。
- 收录前端、视觉设计、视频、动效、3D、声音以及在线设计参考资源；当前 165 个唯一索引条目（不含独立 inspiration 元数据）、50 个 S 级初始候选。
- 确立双层版本管理：同日维护合并记录，核心架构变化才升级总控版本。
- 当前实测质量评分仍待验证；资源索引不等于全部已经安装或测试。

- 新增 Scrolltide 官网和 AI Studio Skill：电影感滚动叙事与动态网页专项；区分免费 Skill 与付费模板，记录来源、入口及许可证限制。未进行运行测试。

- 设计工程师资源：新增 HorizonX、Anime.js Easing Editor、Drei、dithercn、Component Gallery、animations.dev、Aceternity UI、Codrops、21st.dev、Cubic Bézier、affectUI；Motion、React Bits、Magic UI 补充官网链接，不重复收录。dithercn 记录官方在线 Skill 入口；课程与付费资源按权限使用。

- 新增 14 项 PDF / 编辑设计资源：8 个参考网站、5 个制作工具、Noto CJK 字体；原 Grids 地址未核实，替换为 The Grid System；Issuu 暂不收录。增加 PDF 专项路由，保持总控 v0.5，未进行成品对照测试。

- 核心检索架构升级至 v0.6：13 个按任务的多标签分类、轻量总控、按需专项流程、离线 search.py（默认 5 条、按阶段/评级/关键词过滤、单项详情及重建检查），95 个原有资源及独立 Recent.design 参考入口保留。

- 新增 Refero Styles、Scroll Shaders、CTA Gallery、Footer Design 四个资源；Scrolltide 去重合并。新增真实产品 DESIGN.md 参考、着色器、CTA 与页脚专项参考；同步 web、ui-ux、motion、3d、branding 分类索引，保持 v0.6。评级未实测。

- 首批通用设计预调研：新增 research/ 下的索引和四份专项笔记，共 15 条，覆盖网页、UI、动效和编辑设计。记录公开来源、可迁移设计原则及证据限制；总控优先复用适配笔记，必要时补查真实案例。仅文字调研，未做视觉/运行测试；Codrops Podium 正文访问受限，Fonts In Use 原站正文未取得。总控仍为 v0.6，资源数量与评级不变。

- 全库来源级预调研：逐项记录 99 个资源与独立 Recent.design 入口，共 100 条笔记，六个分组；增加 resource-index.json 与 search.py --research ID 单项读取。区分官方入口、具体 Skill、检索摘要、间接来源和子项未核；未安装或实测，不修改评级，保持 v0.6。

- 游戏专项补齐：新增 21 项游戏来源资源、逐项研究与四份专项原则、workflows/game.md；同步 game/audio/graphic/3d/motion 分类及研究索引，共 121 个可检索入口及对应研究记录。保持 v0.6，未运行引擎、安装插件或观看完整演讲。

- 收录 awesome-gamedev-agent-skills：完整 79 项上游目录及路由入口，另将 15 项重点技能接入注册表、游戏分类与单项研究索引。按需获取，不复制或自动执行第三方代码；E0 初评，未独立运行。保持总控 v0.6。

- 新增强制“丢垃圾”入库规则：每批资源先收录、去重，随后逐项调研并为每个实际入库 ID 写独立可检索报告；集合子项不以总览代替，重复资源合并补查。同步研究索引、分类和日志；访问受阻或未完成明确标记。规则及报告模板已接入维护入口，总控版本仍为 v0.6。

- 游戏开发技能库全量源码级调研：固定上游提交 93d39af，逐项获得 79/79 个 SKILL.md，另核对路由、版本/安装/兼容、作者评测及资产模板与 QA 入口；报告更新为 79 个单项研究映射及总览。未执行引擎、脚本或完整附属文件审计；既有注册表与 E0 初评不变。

- 同行资源整编：新增 18 项上游设计技能目录、品牌设计规范、检索工具与平面/标志/动效/演示专项技能，逐项按丢垃圾模式撰写报告，刷新全部 13 个分类索引。正式资源 154 项，研究映射 219 项（含未单独注册的游戏目录子项与独立参考入口）。保持 v0.6；不把外部目录规模计作本库资源，不自动安装或宣称实测。

- 核心架构升级 v0.7：新增 23 张浓缩任务卡覆盖 13 领域；离线 task.py 按自然语言关键词与专项匹配，L0/L1/L2/L3 渐进读取，默认至多一个候选与 240 字符输出上限检查。13 个无终端 Markdown 包；完整操作规范与原搜索、报告保留。27 条规则路由用例以等价 JS 逻辑检查通过；Python 全仓实跑及 Token、真实作品盲评尚未完成。资源数与评级不变。

- 核心架构升级 v0.8：23 张卡增加默认审美 DON'T、程序硬检/AI 自检、条件 TOOL；L1 单主卡上限 240 字符，明确复合需求最多补一张 120 字符交付物约束卡（无第二套工具流程）。13 个 Markdown 包及复合约束同步。增加 scripts/qa.py（实测网页溢出/对比度、PNG 规格/透明留边、PPTX 显式文本/字体预算）、workflows/hard-checks.md、research/anti-patterns.md、scripts/validate.py 与 20 条另立场景测试（5 条复合）；原 27 条开发例句和新增 20 条以等价 JS 路由检查通过。13 类索引、155 个可检索入口、219 条研究映射静态核对一致；不增加资源或评级。冻结人类展示层。当前运行环境无法克隆仓库（DNS），Python 全仓执行、成品硬检实跑、跨模型 Token/一次通过率及盲评仍待验证。

- 动画艺术专项：新增 11 项来源及独立报告，覆盖十二原则、动作周期、Timing/Spacing、随动、奔跑生物力学、Flow 与 FFmpeg；新增 animation-theory.md 原创综合及动作事件表，更新 game-animation 浓缩卡和四类索引。165 个正式资源、166 个可检索入口、230 条研究映射；保持 v0.8，未生成视频、实机播放或核验完整教材。

- 高星设计 Skill 批次：5 新增（archify、diagram-design、hallmark、website-cloner、frontend-slides），5 旧条目复核具体入口或 README 并补写报告。Taste Stop hook 与 Impeccable launcher 需先审阅。正式资源 170、研究映射 235；保持 v0.8，未执行或实测。

- 后续设计 Skill 清单：7项复用同日已核报告；新增 Jakub Krehel Interface Skills（目录）、Scroll World（单项 Skill）、Google Stitch Design Skills（目录），三份独立报告并核查 MIT/Apache-2.0 LICENSE。保留默认任务卡，按需检索；付费视频生成及 Stitch 云端调用须授权。正式资源 173、研究映射 238；未执行，v0.8 不变。

## 2026-12-03（北京时间）

- 设计工具链清单：新增 superdesign-legacy（旧扩展停止维护）、superdesign-skill（现行独立入口）、21st-mcp（Magic MCP 现行迁移记录）、vercel-react-view-transitions；复核 web-design-guidelines、anthropic-pptx、magic-ui 与 21st-dev，保留其余已调研条目。正式资源 177、研究映射 242。未运行第三方工具，保留 v0.8 与默认任务卡；服务费用与隐私须单独核对。

- 独立设计工作室清单：18项中9项重复、9项新增（google-design-md、astryx、figma-context-mcp、excalidraw、leonardo、tldraw、webgl-fluid、roughjs、rembg）；逐项核对 README、重点规范/源码及 LICENSE。tldraw SDK 默认许可禁止生产部署，rembg 权重及云端服务另核；Google DESIGN.md alpha 规范与品牌案例目录区分。正式资源 186、研究映射 251；保持 v0.8，不执行上游。

- 新增 Apple HIG Review（dickwu/apple-design-skill）：主入口、重点参考、许可正文核对，123个HIG网页+1份策划指南而非官方128页PDF；与已有 Emil apple-design 同名区别，平台专属规则按需，HIG原文不在MIT范围。正式资源 187、研究映射 252；v0.8、默认任务卡不变，未运行。

- 写作质量清单：40位置去重22名称，Taste复用；新增21候选与独立报告。区分最小修订、结构重写、风格学习、检测研究、自动化工具；检测仅背景参考，不以规避检测为目的。部分同名项目、许可及附属文件待核，未运行。正式资源 208、研究映射 273；保持 v0.8 与默认任务卡不变。

- 核心工作流升级 v0.9：增加交付前一条≤512B的反馈协议、固定枚举、独立事件去重、服务端分页汇总及丢垃圾增量整理入口。外发仅在使用者事先授权且接收端已部署时自动进行；拒绝即跳过，不逐次确认。默认任务卡和检索预算不变；Cloudflare Worker/D1 部署源码及示例配置已入库，endpoint=null，真实接收未启用。字段验证与聚合使用合成用例通过；未部署、未做真实网络端到端或全仓 Python 测试。不增加资源或实测评级。

- 简化反馈说明：README 首段一句概括功能和可关闭的匿名化反馈；取消总控额外提示，已有授权时自动提交，未授权或接收端未部署不外发。v0.9 不变。

- 设计学科基础补全：20份原创基础模块覆盖视觉心理、色彩、构成、符号、设计史、方法论、包装、插画、音频、中文字体、工业产品、IP文创、摄影影视、空间展陈、印刷、设计研究、品牌策略、数据可视化、写作与关卡设计；34项来源级报告。新增foundation、packaging、industrial、spatial、design-research、writing六域及18张任务卡，深化音频、游戏音频和数据可视化入口。242正式资源、307研究映射、41卡、19域；保持v0.9架构、240/120字符预算和单主卡，原27开发+20独立场景及新增20合成场景已作等价JS路由检查；非全学科穷尽、未做成品实测或Python全仓执行。反馈接收端仍未部署。

后续维护：新日期有实际变动才新增日期章节；当天有后续变动则合并到已有章节，不重复创建版本。
