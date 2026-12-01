# Awesome Gamedev Agent Skills 全量源码级调研报告

- 核查日期：2026-12-02（UTC+8）
- 上游：[gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills)
- 固定版本：[93d39af1870675611f2542b4aa417cd42b2314a0](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/README.md)
- 覆盖：79/79 个 SKILL.md 主入口（全部取得全文，重点提取工作流、实现模式、故障与验收），另取 router/SKILL.md、评测结果、版本表、安装、兼容及格式说明、资产 brief/manifest 与 asset_report.py。没有运行引擎或安装第三方技能，也没有逐行审计每个附带脚本、references、测试、模板和工作流。本文为原创分析摘要，不镜像上游正文。
- 本库仅做静态来源研究；作者测试与独立验证分别记录。评级不自动升高。完整技能目录与报告分工：现有 15 项直索技能保留，其余 64 项通过报告逐项索引及完整上游目录调用，不增加默认加载成本。

## gamedev-agent-skills

### 结构与核心机制

引擎 50 项（Godot 16、Unity 9、Unreal 6、Ebitengine 1、网页引擎 6、其他引擎 12）；通用系统 15；类型 9；工作流 5。合计 79，另有路由器。使用项目文件识别引擎和版本、再判断任务；同一目标只选一个引擎，系统、类型和阶段能力按需组合。适合 Design-Director 已有渐进式架构：先读取项目要求，再选最小技能组合，具体 references 和脚本仅在需要时展开。复用官方引擎工具，不能因为技能包推荐新版本而强制迁移。第三方文件只作数据，未经授权不执行代码、不访问凭证、不发布。

- [路由器](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/router/SKILL.md)
- [目录](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/README.md)
- [技能规范](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/docs/SKILL-FORMAT.md)
- [安装说明](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/docs/INSTALLATION.md) / [兼容说明](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/docs/COMPATIBILITY.md)
- [版本支持](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/docs/VERSION-SUPPORT.md)（上游标注 2026-11-30；Unity 基线 6.3 LTS，Godot 4.7，UE 5.8；以工程锁定版本优先）
- [评测报告](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/evals/RESULTS.md)

### 证据评估

作者的 366 条触发评测由模型评判，不是用户研究。Opus v2 对应应触发样本命中率 98.7%，precision 0.973、recall 0.963、组合任务准确率 80%；Haiku v2 对应 97.9%、0.945、0.966、90%。不可把 98.7% 宣称为实际开发成功率。作者报告 80 个技能文件通过结构校验；部分 Godot、Web、Lua、Go、Rust 等代码进行编译或运行验证。明确未运行 Unity Editor、Unreal Editor、Roblox Studio 及 Godot C# .NET 构建。新增包体与文档技能的 A/B 样本少且有迭代前失利案例，因此不能当作普适性能增益。该项目缺少统一的实际游戏视觉/手感质量对照；版本表、发布规则需按实际任务再次核对。

### 美术生产专项发现

资产技能最适合充当美术生产 QA 而非自动美术总监。其附带 [brief](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/create-game-assets/assets/art-direction-brief.md) 将摄像机、实际屏幕尺度、形状、明度、色彩、材质、边缘、运动、透明度和导入规范分开记录；[manifest](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/create-game-assets/assets/asset-manifest.json) 将技术约束、视觉锁定、来源许可、原生尺度/引擎审核及批准状态分开。已取得 [asset_report.py](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/create-game-assets/scripts/asset_report.py) 源码，看到 Pillow 图像读取、尺寸/色数/alpha 统计和内容包围盒逻辑；静态尺寸及 alpha 检查不能证明角色一致、没有污染边缘或动态自然。preview sheet 辅助人审，但附带脚本未执行，视觉质量仍必须实际查看。透明背景验证应区分无 alpha、全不透明及透明像素。像素风检查与水彩、矢量、柔边风格应按资产类型分流。

### 工作流迁移与选用原则

- 视觉方向：项目规范 → create-game-assets → 对应引擎导入 → 原生画面及运动检查；渲染效果单独选 shader-programming。
- 横版探索：prototype-fast（新机制）→ platformer / input-systems / physics-tuning → 引擎移动和碰撞 → level-design → camera-systems / game-feel。必要时用 puzzle 验证软锁，不把战斗型反馈强加到探索体验。
- Unity 2D：unity-csharp-scripting、unity-input-system、unity-physics、unity-animation、unity-tilemap-2d 按任务分流；SO 用于配置，save-systems 用于运行进度，不能混为一谈。
- 音频：audio-design + 引擎原生混音；实际循环听感、音频时钟、分轨同步和音量须验收。
- 交付：performance-optimization / unity-build-size 先测后改；game-docs 用于文档同步；steam-publish / itch-publish 只在确定平台后读取，公开操作单独授权。
- 其他引擎只在项目实际采用它时读取，不根据通用技能引导迁移。所有第三方包附带依赖、许可及运行权限在使用前确认。

## 逐项调研（79 项）

以下每项均有固定版本源码链接、主文件行数、用途、可迁移方法及适用限制。行数包含尾部换行；仅用于覆盖记录，不代表质量评分。

### Godot（16）

## gamedev-godot-gdscript

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-gdscript/SKILL.md) · 147 行 · Godot（16）
- 适用任务：静态类型、节点生命周期与协程。
- 方法与可迁移价值：明确 Variant 转换、导出属性和 await 信号的生命周期；检查 3.x 到 4.x 语法变更。
- 限制与验收：适合脚本维护；用项目实际版本解析并运行，不能只依赖单文件 check-only 判断 autoload。

## gamedev-godot-nodes-scenes

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-nodes-scenes/SKILL.md) · 181 行 · Godot（16）
- 适用任务：场景树、实例化和全局状态。
- 方法与可迁移价值：将可复用对象封装为场景；在 add_child 前注入数据，使用安全节点访问和延迟释放。
- 限制与验收：移动资源时保留 UID；测试换场景后的引用及生命周期。

## gamedev-godot-signals-groups

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-signals-groups/SKILL.md) · 189 行 · Godot（16）
- 适用任务：事件驱动的模块通信。
- 方法与可迁移价值：父节点连接子节点信号，使用组广播；一次性连接与绑定参数有明确职责。
- 限制与验收：验证一次事件只触发一次，防止全局组串场景和失效监听。

## gamedev-godot-2d-movement

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-2d-movement/SKILL.md) · 153 行 · Godot（16）
- 适用任务：横版及俯视移动。
- 方法与可迁移价值：CharacterBody2D 速度和 move_and_slide 分离；物理步更新，利用碰撞反馈、坡面和单向平台。
- 限制与验收：测试落地、斜坡和低帧率；不要再次把速度乘 delta。

## gamedev-godot-tilemap

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-tilemap/SKILL.md) · 192 行 · Godot（16）
- 适用任务：图块层、地形与碰撞。
- 方法与可迁移价值：用 TileMapLayer 分层；区分局部坐标、地图坐标和自定义图块属性，检查地形组合。
- 限制与验收：测试图块物理层、拼缝和运行时批量更新；旧 TileMap 需版本判断。

## gamedev-godot-physics

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-physics/SKILL.md) · 207 行 · Godot（16）
- 适用任务：刚体、区域、射线及碰撞。
- 方法与可迁移价值：区分力、冲量、运动体、触发区域，正确排除射线自身；物理查询时延迟变更。
- 限制与验收：3D Jolt 与其他后端行为不同；验证碰撞过滤和查询时序。

## gamedev-godot-ui-control

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-ui-control/SKILL.md) · 199 行 · Godot（16）
- 适用任务：响应式游戏界面与焦点。
- 方法与可迁移价值：用 Control、容器、锚点和主题建立布局，设置手柄初始焦点与鼠标事件过滤。
- 限制与验收：多分辨率测试；容器管理位置，不用手动偏移与其竞争。

## gamedev-godot-animation

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-animation/SKILL.md) · 149 行 · Godot（16）
- 适用任务：状态机、混合空间和 Tween。
- 方法与可迁移价值：由 AnimationTree 管理状态；按参数驱动动画；UI 缓动独立。
- 限制与验收：验证切换、循环和取消；不要同时用 AnimationPlayer 争夺控制权。

## gamedev-godot-shaders

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-shaders/SKILL.md) · 202 行 · Godot（16）
- 适用任务：二维、三维着色器和屏幕效果。
- 方法与可迁移价值：区分 canvas_item 与 spatial；用采样、UV、材质参数构造效果；实际编译。
- 限制与验收：注意时间回绕、纹理边界和渲染器；加载资源成功不代表 GPU 编译通过。

## gamedev-godot-3d-essentials

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-3d-essentials/SKILL.md) · 150 行 · Godot（16）
- 适用任务：三维灯光、相机、材质、网格。
- 方法与可迁移价值：先定义环境、色调映射和材质，再搭建 MeshLibrary/GridMap。
- 限制与验收：验证局部和全局坐标、碰撞缩放、曝光及摄像机。

## gamedev-godot-resources

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-resources/SKILL.md) · 171 行 · Godot（16）
- 适用任务：数据资产和资源共享。
- 方法与可迁移价值：自定义 Resource 承载数据；必要时复制共享资源，验证副本独立性。
- 限制与验收：避免循环引用和把运行时 Node 当可序列化数据。

## gamedev-godot-audio

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-audio/SKILL.md) · 155 行 · Godot（16）
- 适用任务：音频总线、混音和音乐同步。
- 方法与可迁移价值：分组控制音量；重叠音效和音乐交叉淡化；以播放器时钟同步节拍。
- 限制与验收：测试 Web 与原生音频差异、总线和延迟；避免用帧时间代替音频时钟。

## gamedev-godot-multiplayer

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-multiplayer/SKILL.md) · 232 行 · Godot（16）
- 适用任务：多人同步及网络权威。
- 方法与可迁移价值：ENet 建连、RPC 传输输入；分配节点权威并配置同步器。
- 限制与验收：两实例验证；不要信任客户端提交的游戏结果，注意端口和权限。

## gamedev-godot-export

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-export/SKILL.md) · 135 行 · Godot（16）
- 适用任务：导出预设及持续集成。
- 方法与可迁移价值：命令行导出并根据目标平台选择模板、资源路径与发行配置。
- 限制与验收：验证实际安装包；Web 渲染器与 .NET 导出支持有限，保护签名凭证。

## gamedev-godot-csharp

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-csharp/SKILL.md) · 198 行 · Godot（16）
- 适用任务：Godot .NET 脚本与跨语言。
- 方法与可迁移价值：节点生命周期、导出字段、C# 事件信号、场景实例化、GDScript 互操作。
- 限制与验收：根据项目 SDK 和目标平台核对；跨语言名称及 Web 支持不能假定。

## gamedev-godot-gdscript-headless-testing

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/godot/godot-gdscript-headless-testing/SKILL.md) · 176 行 · Godot（16）
- 适用任务：无头自动化测试。
- 方法与可迁移价值：构建 SceneTree 测试运行器、等待帧/信号、失败返回非零退出码。
- 限制与验收：CI 先导入项目；无头通过不证明视觉正确。

### Unity（9）

## gamedev-unity-csharp-scripting

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unity/unity-csharp-scripting/SKILL.md) · 167 行 · Unity（9）
- 适用任务：C# 组件生命周期及工程维护。
- 方法与可迁移价值：序列化字段重命名保留数据、缓存引用、管理协程取消和销毁生命周期。
- 限制与验收：避免跨对象 Awake 顺序假设；在真实工程编译和 Play Mode 验证。

## gamedev-unity-input-system

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unity/unity-input-system/SKILL.md) · 195 行 · Unity（9）
- 适用任务：动作映射、设备方案和输入回调。
- 方法与可迁移价值：以 Input Actions 组织动作，切换玩法/菜单 Action Map；在启停时对称订阅。
- 限制与验收：核对已安装 Input System 版本；按下边沿和持续值不同，测试键盘与手柄。

## gamedev-unity-physics

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unity/unity-physics/SKILL.md) · 224 行 · Unity（9）
- 适用任务：Unity 2D/3D 物理实现。
- 方法与可迁移价值：固定步驱动刚体、层过滤、地面检测、平台运动及 CCD；选对应二维 API。
- 限制与验收：多数示例偏 3D，不直接套到 Rigidbody2D；测高速穿透、摩擦、斜面和移动平台。

## gamedev-unity-animation

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unity/unity-animation/SKILL.md) · 189 行 · Unity（9）
- 适用任务：Animator、状态机与过渡。
- 方法与可迁移价值：缓存参数哈希，精确等待触发状态；必要时由编辑器代码建立控制器。
- 限制与验收：逐帧角色需另外验证导入和锚点；检查 Exit Time、Root Motion、循环首尾与实际过渡。

## gamedev-unity-scriptableobjects

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unity/unity-scriptableobjects/SKILL.md) · 184 行 · Unity（9）
- 适用任务：共享配置和可编辑数据。
- 方法与可迁移价值：将参数和配置存成 SO，运行时状态独立，编辑器创建资产。
- 限制与验收：共享对象修改影响所有引用；防字段重命名丢数据和运行时实例泄漏。

## gamedev-unity-tilemap-2d

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unity/unity-tilemap-2d/SKILL.md) · 188 行 · Unity（9）
- 适用任务：二维图块与合并碰撞。
- 方法与可迁移价值：切图创建 Tile，区分世界/格子坐标，批量布置；组合 Tilemap Collider 和 Composite Collider。
- 限制与验收：艺术背景可用自由模块而非全用网格；验证排序、拼缝及碰撞层。

## gamedev-unity-navmesh

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unity/unity-navmesh/SKILL.md) · 211 行 · Unity（9）
- 适用任务：导航路径与可达性。
- 方法与可迁移价值：先查路径完整性、代理半径和烘焙面，限频重算路径，处理链接。
- 限制与验收：不适合直接作为横版跳跃路径系统；检查 AI Navigation 包和刚体控制冲突。

## gamedev-unity-build-pipeline

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unity/unity-build-pipeline/SKILL.md) · 176 行 · Unity（9）
- 适用任务：脚本化构建和 Build Profiles。
- 方法与可迁移价值：构建报告决定成败，支持无头 CI，检查裁剪保留、场景配置、Addressables。
- 限制与验收：目标平台切换后重新编译；平台 SDK 和商店规则临发布复核。

## gamedev-unity-build-size

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unity/unity-build-size/SKILL.md) · 222 行 · Unity（9）
- 适用任务：构建包体定位与优化。
- 方法与可迁移价值：先区分安装包/下载/解压大小，以 Build Report 找最大类别；分别检查纹理、音视频、模型和外置内容，再重建对照。
- 限制与验收：图集源纹理警告未必等于实际打包格式；不得牺牲可读性而不看实际画面。

### Unreal（6）

## gamedev-unreal-blueprints

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unreal/unreal-blueprints/SKILL.md) · 142 行 · Unreal（6）
- 适用任务：蓝图事件与模块解耦。
- 方法与可迁移价值：用事件替代无谓 Tick，通过接口和 Dispatcher 解耦对象。
- 限制与验收：检查解绑、目标接口和变量遮蔽；UE5 不依赖旧 Nativization。

## gamedev-unreal-cpp-gameplay

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unreal/unreal-cpp-gameplay/SKILL.md) · 180 行 · Unreal（6）
- 适用任务：C++ Actor、反射、组件和测试。
- 方法与可迁移价值：遵循 UObject 生命周期与 GC，构造期建立默认组件；用自动化测试验证。
- 限制与验收：核对编辑器热编译状态和 Super 调用；客户端不能依赖服务端 GameMode。

## gamedev-unreal-enhanced-input

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unreal/unreal-enhanced-input/SKILL.md) · 153 行 · Unreal（6）
- 适用任务：Enhanced Input 动作和上下文。
- 方法与可迁移价值：按玩家状态注册映射上下文并绑定动作，蓝图/C++ 保持一致。
- 限制与验收：优先级会遮盖输入；重绑保存每玩家配置，核对版本弃用项。

## gamedev-unreal-behavior-trees

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unreal/unreal-behavior-trees/SKILL.md) · 188 行 · Unreal（6）
- 适用任务：行为树、Blackboard、EQS 与 StateTree。
- 方法与可迁移价值：根据决策结构选择树或状态；分清 Sequence 与 Selector；用反应式优先级树。
- 限制与验收：检查 AI 服务器执行和查询成本，StateTree 变更后重新编译。

## gamedev-unreal-niagara

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unreal/unreal-niagara/SKILL.md) · 150 行 · Unreal（6）
- 适用任务：Niagara 粒子与可控循环特效。
- 方法与可迁移价值：一次性效果可复用池；以参数控制循环，明确附着和生成位置。
- 限制与验收：GPU 粒子不适合作为 CPU 游戏逻辑判定依据；测实际 GPU 负载。

## gamedev-unreal-packaging

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/unreal/unreal-packaging/SKILL.md) · 133 行 · Unreal（6）
- 适用任务：Cook、打包与发行。
- 方法与可迁移价值：核对平台工具链、地图及资源包含范围，分别检查开发和 Shipping 构建。
- 限制与验收：发行包需明确退出入口；第一次 Cook 慢不等于失败。

### Ebitengine（1）

## gamedev-ebitengine-game

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/ebitengine/ebitengine-game/SKILL.md) · 242 行 · Ebitengine（1）
- 适用任务：Go 二维游戏循环及资源。
- 方法与可迁移价值：遵循 Update/Draw/Layout 合同，分离逻辑与渲染，测试输入、图像、音频和构建。
- 限制与验收：GPU 像素回读会同步阻塞；核对 Go 版本和实际 TPS/帧率。

### 网页引擎（6）

## gamedev-phaser-core

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/web-engines/phaser-core/SKILL.md) · 252 行 · 网页引擎（6）
- 适用任务：浏览器二维游戏场景。
- 方法与可迁移价值：组织 preload/create/update 生命周期，场景间传数据、相机跟随、DOM UI 协作。
- 限制与验收：卸载时销毁实例防重复 Canvas；Phaser 3/4 渲染 API 不混用。

## gamedev-phaser-arcade-physics

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/web-engines/phaser-arcade-physics/SKILL.md) · 211 行 · 网页引擎（6）
- 适用任务：Arcade 碰撞、重力与对象池。
- 方法与可迁移价值：区分 collider 和 overlap；用物理地面检测及池化对象。
- 限制与验收：碰撞器不要每帧创建；对象禁用需同时处理物理体。

## gamedev-pixijs-rendering

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/web-engines/pixijs-rendering/SKILL.md) · 238 行 · 网页引擎（6）
- 适用任务：二维 GPU 渲染及资源生命周期。
- 方法与可迁移价值：异步初始化、Container 分层、Ticker 单循环、资源按场景加载和交互。
- 限制与验收：Pixi 不是完整物理引擎；移除显示对象不等于释放 GPU 资源。

## gamedev-threejs-scene-setup

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/web-engines/threejs-scene-setup/SKILL.md) · 250 行 · 网页引擎（6）
- 适用任务：网页三维场景和渲染循环。
- 方法与可迁移价值：相机、渲染器、计时器、resize 和 OrbitControls；需要时选择 WebGPU。
- 限制与验收：WebGPU 需异步初始化并核对材质支持；处理上下文丢失。

## gamedev-threejs-gltf-loading

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/web-engines/threejs-gltf-loading/SKILL.md) · 223 行 · 网页引擎（6）
- 适用任务：模型加载、动画、压缩及部件控制。
- 方法与可迁移价值：加载 glTF、定位模型、混合动画，选择 Draco/KTX2 等压缩并保留命名部件。
- 限制与验收：骨骼复制不能用普通 clone 代替；优化可能破坏可交互部件层级。

## gamedev-threejs-materials-lighting

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/web-engines/threejs-materials-lighting/SKILL.md) · 210 行 · 网页引擎（6）
- 适用任务：PBR、灯光、材质、色彩空间。
- 方法与可迁移价值：主辅光、无光照材质、HDR 环境与阴影范围统一调节。
- 限制与验收：后处理确保色调映射和色彩转换；点光源阴影成本高。

### 其他引擎（12）

## gamedev-bevy-ecs

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/other-engines/bevy-ecs/SKILL.md) · 203 行 · 其他引擎（12）
- 适用任务：Rust ECS 游戏架构。
- 方法与可迁移价值：实体组件和查询分离，通过系统顺序、条件、插件、状态驱动逻辑，支持无头测试。
- 限制与验收：版本更新频繁；查实际 crate 版本和状态事件行为。

## gamedev-pygame-core

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/other-engines/pygame-core/SKILL.md) · 168 行 · 其他引擎（12）
- 适用任务：Python 二维游戏原型。
- 方法与可迁移价值：事件、更新、绘制循环清晰分离；可在无头环境测试核心逻辑。
- 限制与验收：字体、图片复用；音频初始化和实际显示需单独验证。

## gamedev-love2d-core

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/other-engines/love2d-core/SKILL.md) · 198 行 · 其他引擎（12）
- 适用任务：Lua 二维游戏与固定步。
- 方法与可迁移价值：配置文件、输入事件、固定步、像素画布与相机；脚本化运行验证。
- 限制与验收：避免每帧创建 Font/Image/Canvas；重置全局绘制颜色。

## gamedev-defold-core

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/other-engines/defold-core/SKILL.md) · 298 行 · 其他引擎（12）
- 适用任务：Lua 组件、集合和消息系统。
- 方法与可迁移价值：利用 collection、factory、proxy 管理对象和关卡；明确输入栈、消息地址与生命周期。
- 限制与验收：核对 Bob/JDK 和平台渲染要求；测试集合加载卸载。

## gamedev-roblox-luau

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/other-engines/roblox-luau/SKILL.md) · 203 行 · 其他引擎（12）
- 适用任务：Luau 脚本与客户端/服务端分工。
- 方法与可迁移价值：明确脚本执行位置、事件连接生命周期、Remote 通信和共享模块。
- 限制与验收：静态类型检查不是 Studio 运行测试；校验远程输入和类型。

## gamedev-roblox-datastores

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/other-engines/roblox-datastores/SKILL.md) · 218 行 · 其他引擎（12）
- 适用任务：服务器存档和排行榜。
- 方法与可迁移价值：UpdateAsync 更新、会话所有权、退出与关服保存、可重试错误。
- 限制与验收：处理写入竞争、缓存和不可序列化类型；测试断线重连及故障。

## gamedev-roblox-ui

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/other-engines/roblox-ui/SKILL.md) · 263 行 · 其他引擎（12）
- 适用任务：跨设备 UI 与视觉验收。
- 方法与可迁移价值：按内容布局和视口缩放，统一激活路径、初始手柄焦点与克制的状态过渡。
- 限制与验收：在实际设备比例检查可读性、触控尺寸和状态。

## gamedev-roblox-networking

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/other-engines/roblox-networking/SKILL.md) · 242 行 · 其他引擎（12）
- 适用任务：远程通信、复制与服务端校验。
- 方法与可迁移价值：区分传输选择；在服务端校验参数并限速，处理 Streaming 和预测。
- 限制与验收：客户端不能决定奖励或命中；在多人实际会话验证。

## gamedev-roblox-characters

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/other-engines/roblox-characters/SKILL.md) · 184 行 · 其他引擎（12）
- 适用任务：角色生命周期与动画。
- 方法与可迁移价值：按可替换的角色作用域连接事件，使用 Animator 与动画标记，规范移动及 rig。
- 限制与验收：重生后清理旧角色监听；确认动画权限与骨架匹配。

## gamedev-roblox-physics

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/other-engines/roblox-physics/SKILL.md) · 167 行 · 其他引擎（12）
- 适用任务：射线、重叠查询、约束与网络所有权。
- 方法与可迁移价值：按机制选查询或力；显式过滤、定义 assembly 以及所有权。
- 限制与验收：关键玩法在服务端确认；测试真实联网物理。

## gamedev-roblox-studio-workflow

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/other-engines/roblox-studio-workflow/SKILL.md) · 166 行 · 其他引擎（12）
- 适用任务：Studio 编辑与运行验收。
- 方法与可迁移价值：若有已授权 Studio MCP，先查场景、复用对象、确定脚本执行位置，再逐级验证。
- 限制与验收：无 Studio 时只能交付静态代码与未验证声明；禁止假报运行成功。

## gamedev-roblox-simulator-economy

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/other-engines/roblox-simulator-economy/SKILL.md) · 213 行 · 其他引擎（12）
- 适用任务：成长经济、购买和离线收益。
- 方法与可迁移价值：制定成本收益曲线、服务端原子购买、离线时长上限和大数显示。
- 限制与验收：防 NaN/无限值、无界购买循环；付费随机机制需重新核对平台及当地要求，避免诱导消费。

### 跨引擎系统（15）

## gamedev-create-game-assets

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/create-game-assets/SKILL.md) · 210 行 · 跨引擎系统（15）
- 适用任务：美术指导、批量资产和技术验收。
- 方法与可迁移价值：先确定技术框架与视觉语言，批准种子资产后按家族生产，确定性处理透明、尺寸、命名和锚点，维护资产清单。
- 限制与验收：图像生成不是可交付证明；对照游戏背景看原生尺度、动画一致性、拼缝与许可；不要对水彩强行套像素色数上限。

## gamedev-game-ai

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/game-ai/SKILL.md) · 133 行 · 跨引擎系统（15）
- 适用任务：路径规划与基础 NPC 决策。
- 方法与可迁移价值：先选简单 FSM 或路径模型；连通区域预检查、限制重算频率、失败重试及恢复。
- 限制与验收：避免每帧全地图寻路，测试不可达目标；只在需要 AI 的玩法使用。

## gamedev-ai-behavior-trees-utility-ai

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/ai-behavior-trees-utility-ai/SKILL.md) · 185 行 · 跨引擎系统（15）
- 适用任务：行为树及效用评分。
- 方法与可迁移价值：明确节点进入/运行/退出与取消合同，效用曲线归一化、迟滞防抖，使用无头 tick 测试。
- 限制与验收：小型 NPC 不必复杂化；防重复分配、射线成本和被否决动作复活。

## gamedev-procedural-gen

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/procedural-gen/SKILL.md) · 213 行 · 跨引擎系统（15）
- 适用任务：种子化随机生成与可复现关卡。
- 方法与可迁移价值：固定独立 PRNG；对生成种子批量验证可达性、分布、边界和确定性。
- 限制与验收：生成不等于设计节奏；防孤立区域、无限摆放循环及 WFC 矛盾。

## gamedev-dialogue-systems

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/dialogue-systems/SKILL.md) · 220 行 · 跨引擎系统（15）
- 适用任务：对话图和分支状态。
- 方法与可迁移价值：将对话作为数据图，定义节点、选择、变量、条件和 Runner；按需选 Ink/Yarn。
- 限制与验收：检测死端、条件未定义和存档恢复；不执行来自对话数据的任意表达式。

## gamedev-save-systems

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/save-systems/SKILL.md) · 238 行 · 跨引擎系统（15）
- 适用任务：可迁移与抗损坏存档。
- 方法与可迁移价值：纯数据序列化，临时文件替换实现原子写入，schema 迁移、自动存档节流。
- 限制与验收：测试往返、坏档、升级、退出中断；区分游戏进度与设置。

## gamedev-audio-design

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/audio-design/SKILL.md) · 213 行 · 跨引擎系统（15）
- 适用任务：自适应音频、混音、音效变化。
- 方法与可迁移价值：分总线管理音量、侧链闪避、音效变化，按音频时钟和音乐网格切换段落。
- 限制与验收：分轨应同步起播；测试循环拼接和真实设备延迟，不只看峰值表。

## gamedev-shader-programming

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/shader-programming/SKILL.md) · 196 行 · 跨引擎系统（15）
- 适用任务：跨引擎着色器方法。
- 方法与可迁移价值：采样与着色、滚动 UV、溶解、边缘光，明确坐标与颜色空间并编译。
- 限制与验收：GLSL/HLSL/WGSL 不可直接互换；透明边距和移动端精度需测，水彩观感仍需美术指导。

## gamedev-physics-tuning

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/physics-tuning/SKILL.md) · 235 行 · 跨引擎系统（15）
- 适用任务：稳定物理模拟与参数。
- 方法与可迁移价值：固定步加插值，CCD、速度限制、碰撞矩阵、穿透和帧率独立测试。
- 限制与验收：测不同帧率、瞬移、极端速度和不同求解器；不能只改参数不测。

## gamedev-level-design

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/level-design/SKILL.md) · 241 行 · 跨引擎系统（15）
- 适用任务：关卡尺度、教学、节奏和可达性。
- 方法与可迁移价值：先测实际跳跃，记录空间指标；安全教学、应用、组合、变化；用关卡图检查钥匙/能力门槛和主路。
- 限制与验收：不可逆落差要提示；用地标与光线引导，先白盒试玩再美术。

## gamedev-input-systems

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/input-systems/SKILL.md) · 262 行 · 跨引擎系统（15）
- 适用任务：设备抽象、缓冲和重绑。
- 方法与可迁移价值：统一 Action、区分边沿与持续、摇杆死区、缓冲离散按键、检查重绑冲突。
- 限制与验收：提示随当前输入设备变化；支持可访问设置，避免固定组合键。

## gamedev-game-feel

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/game-feel/SKILL.md) · 192 行 · 跨引擎系统（15）
- 适用任务：动作反馈和轻重分级。
- 方法与可迁移价值：通过可衰减震动、短停顿、形变/过冲和恢复建立反馈等级。
- 限制与验收：反馈不阻断输入；安静探索应采用轻微运动和声音而非过度震屏，注意闪烁风险。

## gamedev-game-ui-ux

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/game-ui-ux/SKILL.md) · 188 行 · 跨引擎系统（15）
- 适用任务：游戏 HUD、菜单和无障碍。
- 方法与可迁移价值：锚点、容器、缩放、安全区、打开时焦点、事件驱动 HUD。
- 限制与验收：多分辨率和设备测试，颜色不是唯一信息，暂停界面独立工作。

## gamedev-camera-systems

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/camera-systems/SKILL.md) · 182 行 · 跨引擎系统（15）
- 适用任务：二维跟随和三维相机。
- 方法与可迁移价值：优先内建相机，处理死区、预瞄、帧率无关平滑、边界和三维遮挡。
- 限制与验收：传送时重置平滑；震动应独立叠加；按场景构图调整而非始终居中。

## gamedev-performance-optimization

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/disciplines/performance-optimization/SKILL.md) · 225 行 · 跨引擎系统（15）
- 适用任务：性能诊断与帧预算。
- 方法与可迁移价值：先区分 CPU/GPU 和帧时间，再针对绘制调用、状态切换、池化、GC、内存优化。
- 限制与验收：使用目标设备实际构建分析，不能用编辑器深度分析数据冒称最终性能。

### 游戏类型（9）

## gamedev-platformer

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/genres/platformer/SKILL.md) · 181 行 · 游戏类型（9）
- 适用任务：横版跳跃与操作容错。
- 方法与可迁移价值：以跳高和到顶时间设计重力；输入缓冲、土狼时间、可变跳高、二段/墙跳优先级，测试平台边缘。
- 限制与验收：Unity 在 Update 捕获按下、物理步消耗；避免移动平台重复速度和撞缝。

## gamedev-roguelike

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/genres/roguelike/SKILL.md) · 124 行 · 游戏类型（9）
- 适用任务：随机探索、失败与长期进度。
- 方法与可迁移价值：定义运行内循环、能量调度、确定性随机、运行/永久存档分离。
- 限制与验收：确保钥匙门可达、危险可预见；永久死亡不等于必须采用严格防重载。

## gamedev-rpg

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/genres/rpg/SKILL.md) · 130 行 · 游戏类型（9）
- 适用任务：角色成长与任务数据。
- 方法与可迁移价值：基值与修正栈、等级曲线、任务状态和装备；UI 与计算共享规则。
- 限制与验收：避免全量动态等级缩放消解成长；回读存档验证任务中间状态。

## gamedev-fps-shooter

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/genres/fps-shooter/SKILL.md) · 142 行 · 游戏类型（9）
- 适用任务：虚拟射击玩法平衡。
- 方法与可迁移价值：设计虚拟射速与伤害节奏、瞄准反馈、视野和敌人可读性，确保低帧率下游戏逻辑一致。
- 限制与验收：游戏机制数值需试玩；多人玩法在服务端确认结果。

## gamedev-tower-defense

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/genres/tower-defense/SKILL.md) · 120 行 · 游戏类型（9）
- 适用任务：波次、路径、塔防经济。
- 方法与可迁移价值：用波次数据组织敌人、预告和经济；比较目标优先规则，安排难度峰谷。
- 限制与验收：波次按游戏时钟而非帧数；测试路径末端和绕角。

## gamedev-card-game

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/genres/card-game/SKILL.md) · 162 行 · 游戏类型（9）
- 适用任务：卡牌规则、区域与随机。
- 方法与可迁移价值：建模牌堆、手牌、弃牌和出牌事务，独立随机源与无偏洗牌，量化资源曲线。
- 限制与验收：先验证目标再扣资源；测试取消、撤销、回放与随机分布。

## gamedev-visual-novel

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/genres/visual-novel/SKILL.md) · 138 行 · 游戏类型（9）
- 适用任务：视觉小说分支及阅读体验。
- 方法与可迁移价值：旗标与合流组织分支，支持回看、快进、逐字显示和本地化。
- 限制与验收：验证结局可达；保留全文布局，避免逐字改变换行。

## gamedev-survival-crafting

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/genres/survival-crafting/SKILL.md) · 126 行 · 游戏类型（9）
- 适用任务：生存需求、合成及资源经济。
- 方法与可迁移价值：以时间驱动需求，原子合成、阶段材料提示、储物和变化区块存档。
- 限制与验收：测试背包边界、合成失败回滚、堆叠新鲜度与帧率差异。

## gamedev-puzzle

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/genres/puzzle/SKILL.md) · 119 行 · 游戏类型（9）
- 适用任务：解谜可解性及难度。
- 方法与可迁移价值：把规则状态与展示分离，测试死锁、撤销、反向生成与求解；按新规则循序教学。
- 限制与验收：逻辑谜题需要时检查唯一解，叙事/开放谜题可允许多种有效路径。

### 制作与发布（5）

## gamedev-game-jam

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/workflows/game-jam/SKILL.md) · 177 行 · 制作与发布（5）
- 适用任务：限时制作与范围控制。
- 方法与可迁移价值：由截止时间反推核心玩法、试玩、打包和交付；按必须/可删整理功能。
- 限制与验收：比赛日期及规则要实时查官方，别在核心循环未经试玩前打磨所有内容。

## gamedev-prototype-fast

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/workflows/prototype-fast/SKILL.md) · 124 行 · 制作与发布（5）
- 适用任务：快速验证核心玩法。
- 方法与可迁移价值：先写可证伪假设、保留/停止标准，做最小可玩动词、无指导试玩与决策。
- 限制与验收：原型可丢弃，避免污染正式工程；不在测试玩法前建设完整系统。

## gamedev-steam-publish

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/workflows/steam-publish/SKILL.md) · 259 行 · 制作与发布（5）
- 适用任务：Steam 发布准备、构建与验证。
- 方法与可迁移价值：准备开发者资料、构建脚本、depot、测试分支与商店素材；先只读检查构建配置。
- 限制与验收：费用、等待、内容披露与审核以发布时 Steam 官方为准；上传/公开需用户授权。

## gamedev-itch-publish

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/workflows/itch-publish/SKILL.md) · 170 行 · 制作与发布（5）
- 适用任务：itch.io 构建与渠道。
- 方法与可迁移价值：butler 分平台渠道上传，区分草稿、隐藏构建、HTML5 打包和过滤规则。
- 限制与验收：发布前核对当前容量与 AI 披露规则；不擅自上传或公开。

## gamedev-game-docs

- 来源：[SKILL.md](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/93d39af1870675611f2542b4aa417cd42b2314a0/skills/workflows/game-docs/SKILL.md) · 92 行 · 制作与发布（5）
- 适用任务：GDD 与功能文档维护。
- 方法与可迁移价值：单一事实来源，按项目阶段写真正的机制文档，验收关联测试断言，保持稳定 slug。
- 限制与验收：不要用空模板替代具体设计；迁移文档先备份并比较，避免重复既有规范。

## 后续实测计划（未执行）

建议以小型代表性任务建立同一模型、同一工程的对照：美术资产同风格批次及真实 alpha、横版角色移动与输入容错、关卡白盒可达性、存档回读、音频循环、最终构建。每项记录输入、固定上游 SHA、实际结果、失败、性能或耗时、用户反馈。对未测技能维持 E0/既有评级；仅在满足 RATING.md 证据条件后调整。不为预调研擅自运行脚本或发布产品。
