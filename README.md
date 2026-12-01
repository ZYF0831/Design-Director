# Design Director / 设计总控

跨 Agent 的公开设计知识库与按需技能调度器。不是模型训练，不需要预装所有第三方技能。

## 快速使用
将下面这句话发给 Codex、Claude Code 或 Antigravity：

> 从 https://github.com/ZYF0831/Design-Director 读取 SKILL.md，默认运行 scripts/task.py 返回一张浓缩卡，无终端读取 packets/ 对应领域；仅遇缺口使用 scripts/search.py 或 indexes/，按其中流程完成当前设计任务。只下载需要的技能；优先缓存，禁止自动运行第三方脚本。

具备 Git 与终端的 Agent 也可以克隆仓库，然后按其宿主的 Skill 安装方式将此目录注册为 design-director。宿主的自动发现路径与版本可能不同。仅粘贴链接不等同于永久安装。

```bash
git clone https://github.com/ZYF0831/Design-Director.git
cd Design-Director
python scripts/fetch.py list
python scripts/fetch.py get taste
```

Python 3.9+，仅标准库。按需下载指定 Skill 子目录至用户缓存；首次锁定上游提交，后续离线读取；显式 --refresh 才更新。公共 GitHub API 有频率限制，下载异常会报错。下载不执行、不注册第三方代码。外部路径或运行时依赖可能需要按需另行获取。

## 扩展
新增资源须遵循 [MAINTENANCE.md](MAINTENANCE.md) 的强制“丢垃圾”入库规则：收录、去重后逐项调研，按 [报告模板](research/README.md) 写入每个独立资源的研究记录，再同步研究与分类索引及当日更新日志。Skill 填 id、type=skill、repository、path、ref、stage、trigger，库与工具仅作为索引。可将 ref 固定到经过审查的提交 SHA。新资源需确认许可证、来源与权限。所有第三方版权归其作者，本仓库仅保存索引与原创总控逻辑。

## 文件
- SKILL.md：总控流程
- registry.json：完整资源索引（含 Recent.design 精选技能）
- preferences.md：默认设计原则（待用户逐步修订）
- scripts/fetch.py：按需缓存下载器
- RATING.md：评级、验证、评分与冲突去重规则

v0.7：并非自动执行系统服务；由 Agent 根据总控指令主动调用。不同宿主的联网、终端和浏览器权限决定实际能力。

## Recent.design
已收录网站精选的 25 项技能目录。canvas-design 与 frontend-design 加入下载器索引；其余未确认实际入口的项目需先核对上游结构，同源技能复用现有条目。目录已收录不代表每项都完成端到端下载验证。

## 评级系统 v1.0
每项资源具有 S/A/B 推荐优先级、独立证据等级 E0–E3、实测质量分（当前均为空）、验证状态与成本记录。S 不是必须加载项；按任务匹配、可信证据、优先级、缓存与成本逐级筛选。D 为暂停使用。详见 [RATING.md](RATING.md)。


## 人类可视化目录
仓库根目录 index.html 是响应式中文资源目录，与 Agent 共用 registry.json。支持关键词搜索、工作阶段/评级/来源筛选、排序、展开详情、来源跳转和复制 Agent 指令；相同 ID 合并，同源专项命令单独显示。统计随索引更新，无需另维护一份数据。网站是只读浏览界面，修改资源仍需更新仓库文件。

### GitHub Pages 首次启用
打开本仓库 Settings → Pages，在 Build and deployment 中选择 Deploy from a branch，Branch 选择 main，目录选择 / (root)，保存。部署成功后，从 Pages 设置页提供的 Visit site 链接访问。预计地址：https://zyf0831.github.io/Design-Director/ （启用并部署成功后才可访问）。

本地预览：在仓库根目录运行 python -m http.server 8000，然后打开 http://localhost:8000/ 。不要直接双击 HTML，因为浏览器可能禁止本地文件读取 JSON。


## 视频、动效、3D、音频（v0.4）
新增 19 个资源，Emil Skills 复用已有条目。支持视频分镜与制作、网页动效、Blender/Three.js、声音和渲染管线；仍按需加载。根目录技能先直接读取 entry_file，目录型技能先选具体子技能。第三方工具运行、API费用、许可证与兼容性尚需按任务核验。


## 在线设计资源（v0.5）
新增 MotionSites、60fps、MotionSites Studio、Retouche、Curated、Fontshare、Spline 七个网址资源，统一加入 registry.json；网站、字体与在线工具不使用 Skill 下载器。官方首页已核对，未做实际使用或完整许可审计。


## 版本与日常维护

采用双层版本管理：
- **总控版本**（当前 v0.7）：仅在调度架构、评级机制、下载器接口或核心工作流发生实质性变化时升级；普通资源收录、评级调整、链接修复和文档修订不升级总控版本。
- **资源快照日期**（YYYY-MM-DD）：以北京时间 UTC+8 为日界。首次有资源或维护变动时建立当天的 CHANGELOG.md 条目；同一天的后续修改合并到该日期下，不新建版本号。同一天允许多次 Git 提交，变更即时生效。
- 无变化则不更新日期、不发布空版本。需要正式发版时由维护者集中审核；默认不创建每日 GitHub Release 或定时任务。
- 每次维护先读取 CHANGELOG.md，保留历史，追加或合并当天记录。所有 Agent 维护此仓库时遵循此规则。同步 main 即可获取最新资源，不必等待正式版本。第三方 Skill 缓存升级仍需遵循各自的版本锁定规则。

## PDF / 编辑设计资源
增加 8 个编辑设计参考站、5 个 PDF 排版工具与 Noto CJK 字体。总控依据交付物选择专项路由，优先宿主已有工具；逐页渲染检查，避免将网页 UI 模板套用到印刷设计。评级为初步候选，尚未实测。详见 [workflows/pdf.md](workflows/pdf.md)。

## 完整资源检索（v0.6 兼容接口）
v0.7 优先使用下文任务卡；完整索引作为缺口回退，不把整份 registry.json 交给模型。具备终端时在仓库根目录运行：
```bash
python scripts/search.py --task pdf --tier S --limit 5
python scripts/search.py --task web --stage plan --limit 3
python scripts/search.py --show typst
python scripts/search.py --domains
```
无终端直接读 [indexes/pdf.json](indexes/pdf.json) 等分类文件。共 13 个领域索引；完整记录以 registry.json 为准，索引以 routing.json 的多标签映射生成。额外可检索 Recent.design 参考入口不计入唯一资源统计。
维护时使用 `python scripts/search.py --rebuild --check`，详见 [MAINTENANCE.md](MAINTENANCE.md)。专项说明已拆至 workflows/，避免每次加载所有设计领域。

## 设计预调研缓存
[research/README.md](research/README.md) 指向网页、产品 UI、动效、编辑设计四份研究笔记。普通任务先复用适配原则，再决定是否联网；新风格和精确视觉匹配仍需看实际案例。首批 15 条均保留来源与证据边界，不复制素材、付费内容或完整第三方设计规范。未实测的资源评级不变。

### 全库逐项预调研（2026-12-02）
覆盖 99 个资源 ID 与独立 Recent.design 入口（共 100 条）。[research/resource-index.json](research/resource-index.json) 按 ID 定位笔记；运行 `python scripts/search.py --research typst` 仅返回对应条目。文字资料、官方目录、检索摘要和实际测试分别记录；不宣称已审阅全部案例、执行技能或读过付费课程。六个分组位于 [research/resources/](research/resources/)。

## 游戏专项
[workflows/game.md](workflows/game.md) 负责按游戏任务路由。研究按美术、关卡/叙事、逐帧/手感和引擎生产分拆；本轮新增 21 项资源，包括 Unity 官方技能目录、关卡教材和开发者经验。原有评级体系不变，未执行第三方工具。总控版本 v0.6。

## 同行成果复用
通过 [同行研究报告](research/resources/peer-curation.md) 发现和借鉴上游技能与设计规范目录。优先本库已验证路径和原作者文档，按需探索外部目录；不递归启用多个总控、不全量安装、不以外部目录规模冒充本库独立资源。当前正式资源 154 项；研究索引 219 项（含外部游戏目录研究）。

## v0.7 极低消耗任务卡（当前默认）
```bash
python scripts/task.py "二维手绘游戏角色跑步动画"
python scripts/task.py "制作毕业答辩PPT" --level 2
python scripts/task.py --check
```
默认一张卡：美学原则、验收、至多一个可选候选。13 领域共 23 张卡，L0 小改无需查询；L2/L3 才展开备选/深度资料；无终端读 packets/<domain>.md。旧检索和完整调研均保留。规则匹配不是语义模型，遇歧义显式指定领域，未命中回退检索。零新增依赖、零外部 API。90% 额外 Token 降耗、精准与审美提升需实际对照评测。
