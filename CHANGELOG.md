# 更新日志

总控版本：v0.6  
资源快照日期：2026-12-02（UTC+8）

## 2026-12-02
- 建立设计总控、资源索引、下载缓存脚本、评级体系及可视化目录。
- 收录前端、视觉设计、视频、动效、3D、声音以及在线设计参考资源；当前 120 个唯一索引条目（不含独立 inspiration 元数据）、35 个 S 级初始候选。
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

后续维护：新日期有实际变动才新增日期章节；当天有后续变动则合并到已有章节，不重复创建版本。
