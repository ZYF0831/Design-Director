# 游戏制作 · 逐项来源级研究

核查日期：2026-12-02。下列应用建议为原创归纳，来源为本轮官方文档、公开访谈或检索摘要；未观看完整演讲/视频，未安装、运行或实测第三方工具。游戏资产许可逐项核查。

## unity-official-skills
来源：https://github.com/Unity-Technologies/skills  
证据：官方仓库页面  
专项：unity  
用途及可复用规则：按 Unity 工程实际版本和任务选择官方技能，优先包管理、工程配置与验证，不全量安装。  
限制：Unity 官方仓库；具体子技能、当前版本、依赖及入口须按任务核对。无执行测试。

## unity-2d-workflow
来源：https://docs.unity3d.com/6000.1/Documentation/Manual/2d-game-creation-wokflow.html  
证据：Unity 6.1 官方手册正文  
专项：unity  
用途及可复用规则：Sprite 导入、Sorting Layers/Groups、Atlas、Tilemap、Sprite Shape、逐帧与骨骼动画、URP 2D 光照按需求选用。  
限制：依据本地 Unity 及渲染管线版本核对 API；非可下载 Skill。

## level-design-book
来源：https://book.leveldesignbook.com/process/overview  
证据：公开专业教材及章节  
专项：level-design  
用途及可复用规则：先测玩家尺度与移动能力，再白盒、试玩、迭代，最后美术；用路径、地标和空间节奏引导。  
限制：以三维案例为主；二维平台关卡须重新测量，不照搬数值。

## modular-kit-design
来源：https://book.leveldesignbook.com/process/blockout/metrics/modular  
证据：教材章节正文  
专项：environment  
用途及可复用规则：先做核心模块、确定尺寸占地和拼接规则，测试环路、堆叠、缺口及碰撞，再制作美术变体。  
限制：来源为三维模组方法，二维使用须独立定义接缝、锚点、厚度和碰撞；同源 level-design-book。

## celeste-forgiveness
来源：https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html  
证据：开发者原文  
专项：game-feel  
用途及可复用规则：按玩家意图调节土狼时间、跳跃缓冲、峰值重力、边角修正等；记录参数与测试场景，避免误触发。  
限制：原作技术不是必须全用；不要照搬参数，按项目难度、手感和机制设计测试。

## celeste-level-design-gdc
来源：https://gdcvault.com/play/1024307/Level-Design-Workshop-Designing-Celeste  
证据：GDC 官方演讲摘要  
专项：level-design  
用途及可复用规则：研究关卡组织、区域连接与故事元素，关注单一机制从介绍到组合的过程。  
限制：本轮只核对演讲摘要，未观看演讲全文。

## nomada-gris-art
来源：https://www.gamereactor.eu/news/715353/What%2Bdoes%2BGRIS%2Bmean%2BWe%2Btalk%2Bto%2BNomada%2BStudio/  
证据：开发团队采访报道  
专项：art-direction  
用途及可复用规则：将色彩、插画、动画、音乐作为整体美术语言；先确定视觉母题、对比与情绪变化，再选技术。  
限制：文字访谈；未逐帧视觉分析，不复刻 GRIS 资产或造型。

## nomada-neva-production
来源：https://www.youtube.com/watch?v=UZKYALXHNkg  
证据：Unity 官方视频简介  
专项：art-direction  
用途及可复用规则：让美术师以可复用工具制作资产，同时集中控制纹理尺寸、内存与构建测试。  
限制：只核对 Unity 视频简介，未观看完整视频；具体工具实现不能由简介推断。

## krita-animation
来源：https://docs.krita.org/en/user_manual/animation.html  
证据：官方动画文档  
专项：animation  
用途及可复用规则：以关键姿势、时间轴与洋葱皮检查逐帧手绘动画；分镜头或动作管理内存，输出 PNG 序列并验证透明边缘。  
限制：帧率与动作需求由项目确定；未运行；非自动补间万能工具。

## aseprite-animation
来源：https://aseprite.org/docs/animation/  
证据：官方动画、标签和精灵图文档  
专项：animation  
用途及可复用规则：按动作标记帧区间，用洋葱皮检查运动及循环，导出 spritesheet 与帧数据。  
限制：商业工具的购买与源码许可需确认；更适合像素风，非像素高清手绘优先适配其他工具。

## spine-animation
来源：https://us.esotericsoftware.com/spine-getting-started  
证据：官方指南及许可页  
专项：animation  
用途及可复用规则：分件角色骨骼动画适合高复用动作、皮肤变体与局部随动；检查轮廓形变及运行时适配。  
限制：付费编辑器及运行时有独立许可约束；逐帧动画项目不强制更换骨骼流程。许可：https://esotericsoftware.com/spine-editor-license

## unity-2d-techdemos
来源：https://github.com/Unity-Technologies/2d-techdemos  
证据：Unity 官方示例仓库  
专项：unity  
用途及可复用规则：选择与当前 2D 功能相符的最小示例，用单独测试工程理解 Tilemap、Physics 2D 等行为。  
限制：先核对示例 Unity 版本、依赖及许可，不直接覆盖正式项目。

## unity-spriteshape-samples
来源：https://github.com/Unity-Technologies/2d-spriteshape-samples  
证据：Unity 官方示例及文档  
专项：environment  
用途及可复用规则：有机地形可考虑样条轮廓和可复用边缘图块；检查地面连续性、角点和碰撞。  
限制：旧示例可能不兼容当前包版本；规则几何建筑可优先普通 Sprite 模块。

## unity-2d-renderer-samples
来源：https://github.com/Unity-Technologies/2d-renderer-samples  
证据：Unity 官方示例仓库  
专项：shaders  
用途及可复用规则：以最小场景检查 2D 灯光、图层、阴影及色彩叙事；保持手绘材质和可玩区域清晰。  
限制：URP 及版本依赖；不把灯光堆叠当作提高美术质量，性能须实测。

## unity-mcp-coplay
来源：https://github.com/CoplayDev/unity-mcp  
证据：社区官方仓库  
专项：unity  
用途及可复用规则：在用户授权并备份后，通过连接的编辑器操作场景、对象、脚本、材质与测试；先做小范围验证。  
限制：非 Unity 官方产品；本地服务与编辑器权限可能很高，审查源码和安装方式，不自动安装、执行或上传。

## kenney-assets
来源：https://kenney.nl/assets/development-essentials  
证据：官方搜索摘要及作者 itch.io 页面  
专项：environment  
用途及可复用规则：使用明确标记 CC0 的资产进行白盒原型、占位 UI 与基础图标，保持最终美术可替换。  
限制：原站抓取受限，逐包核对许可文件；不默认第三方素材或付费集合均可随意分发。

## lospec
来源：https://lospec.com/pixel-art-tutorials  
证据：教程目录检索摘要  
专项：art-direction  
用途及可复用规则：像素游戏按有限调色板、轮廓与色块组织视觉；可选择具体教程练习。  
限制：教程与调色板许可分别确认；非像素风项目不强制应用像素网格。

## ink-narrative
来源：https://www.inklestudios.com/ink/  
证据：inkle 官方首页  
专项：narrative  
用途及可复用规则：分支叙事通过文本、变量、条件和事件组织；把叙事状态与表现层分离。  
限制：环境叙事或无线性对白项目未必需要；引擎集成版本、许可需核验。

## unity-audio-mixer
来源：https://docs.unity3d.com/cn/6000.0/ScriptReference/Audio.AudioMixerSnapshot.html  
证据：Unity 官方 API 文档及 mixer 文档摘要  
专项：audio  
用途及可复用规则：将音乐、环境音、动作反馈分组，借混音快照和过渡响应区域及状态变化；先做原生方案。  
限制：混音快照不等于完整节拍同步系统；动态分层、循环与过渡须试听实测。

## game-accessibility-guidelines
来源：https://gameaccessibilityguidelines.com/basic/  
证据：公开行业指南  
专项：qa  
用途及可复用规则：把操作设置、可读性、颜色以外的提示、声音替代信息和可选辅助纳入设计与试玩。  
限制：按游戏机制、目标平台与受众选择适用条目，不能仅凭清单声称完全无障碍。

## godot-sprite-animation
来源：https://docs.godotengine.org/en/stable/tutorials/2d/2d_sprite_animation.html  
证据：Godot 官方文档  
专项：unity  
用途及可复用规则：Godot 项目按 SpriteFrames/AnimatedSprite2D 或 AnimationPlayer 的实际需求管理帧动画。  
限制：仅 Godot 任务调用；不要引导 Unity 项目迁移引擎。
