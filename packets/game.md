# game · 任务知识包

只读最相关一节；DON'T 为默认审美约束，明确风格可覆盖，安全/可用性不可覆盖。工具仅缺口触发。

## game
关键词：游戏、game、unity、godot、横版
DO：先定义玩法和美术语言，测角色尺度与可达性；白盒纵切片通过后再量产。
DON'T：禁美术先于白盒、不可达平台、无反馈操作。
硬检：引擎测试碰撞、可达性、帧率与输入。
自检：实机验证手感、镜头和引导。
TOOL：需关卡方法 -> level-design-book
备选（非同时加载）：unity-2d-workflow
深化：workflows/game.md

## game-animation
关键词：逐帧、精灵图、跑步动画、角色动画、sprite sheet
DO：先定关键姿势、支撑/腾空、重心弧线与节拍；间距控制加减速；衣发分段延迟，保持比例与锚点。
DON'T：禁双脚同相、支撑脚滑移、等速机械补间、衣发刚性摆动、重复终帧。
硬检：qa png：帧尺寸/数量；引擎查 pivot、切片。
自检：实播查接触/重心/随动/剪影；真实移速下查滑步，验证首尾相位。
TOOL：需参考图生成连续动作视频 -> google-flow-video
备选（非同时加载）：krita-animation
深化：research/game/animation-feel.md

## game-environment
关键词：场景拆件、模块化场景、平台地形、游戏场景、关卡美术
DO：先定可走层、背景层、遮挡层；统一尺寸、接缝、锚点和碰撞；用明度层级引导。
DON'T：禁背景冒充平台、悬空接缝、无可达路径。
硬检：qa png 核对同规格模块尺寸；引擎查碰撞/接缝。
自检：镜头内可走层明确；实机走跳长链。
TOOL：需模块规划 -> modular-kit-design
备选（非同时加载）：unity-spriteshape-samples
深化：research/game/level-design.md

## game-feel
关键词：游戏手感、土狼时间、跳跃缓冲、二段跳、攀爬
DO：按玩家意图设计输入宽容度、重心、反馈与状态连续性；逐个调整参数。
DON'T：禁只改视觉不测输入、无约束吸附。
硬检：引擎记录输入、状态、碰撞和边界测试。
自检：实机测边缘、连按、落地、墙面和反馈。
TOOL：需平台动作容错方法 -> celeste-forgiveness
备选（非同时加载）：unity-2d-techdemos
深化：research/game/animation-feel.md

## game-art
关键词：游戏美术、色彩脚本、手绘游戏、环境叙事、game art
DO：用剪影、形状语法、色彩脚本、空间层次表达情绪；以实机画面而非大图判断。
DON'T：禁交互层背景同明度、剪影混乱、堆细节。
硬检：原生工具核对分层、尺寸及色板约束。
自检：实机镜头看可走层、主角轮廓、章节一致性。
TOOL：需手绘游戏艺术参考 -> nomada-gris-art
备选（非同时加载）：canvas-design
深化：research/game/art-direction.md

## game-unity
关键词：unity导入、unity 2d、sprite导入、sprite atlas、sprite shape
DO：保持现有引擎版本；统一 PPU、pivot、图层、纹理规格和碰撞规则。
DON'T：禁随意改 PPU/pivot、压缩导致杂边、层级混乱。
硬检：引擎查导入参数、碰撞、渲染顺序。
自检：小场景验证导入、内存、操作。
TOOL：需 Unity 2D 导入规范 -> unity-2d-workflow
备选（非同时加载）：unity-official-skills
深化：research/game/production.md

## game-audio
关键词：游戏配乐、游戏音效、unity音频、unity audio、game audio
DO：音乐、环境和动作反馈分组；以情绪、节奏及空间组织混音与过渡。
DON'T：禁循环爆音、效果遮盖交互、无音量选项。
硬检：引擎/音频工具查削波、分组、循环点。
自检：实机试听转场、音量与静音。
TOOL：需 Unity 音频混音 -> unity-audio-mixer
深化：research/foundations/audio.md

## game-level
关键词：关卡设计、谜题设计、解谜机制、关卡拓扑、关卡白盒
DO：按机制与学习目标组织教学、练习、组合；先画拓扑和谜题状态，再实参白盒。
DON'T：禁不可达、软锁及无意义支路。
硬检：引擎测跳距、重置、检查点及可解性。
自检：新手实玩查引导、节奏与反馈。
TOOL：需完整关卡空间方法 -> level-design-book
备选（非同时加载）：gamedev-puzzle
深化：research/foundations/game-level.md
