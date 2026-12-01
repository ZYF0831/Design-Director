# game · 任务知识包
只读最贴合任务的一节。已有项目/宿主优先；候选非必装，备选仅主方案不足时使用。

## game
关键词：游戏、game、unity、godot、横版
设计：先定义玩法和美术语言，测角色尺度与可达性；白盒纵切片通过后再量产。
验收：实机检查碰撞、手感、镜头、视觉引导与性能。
候选：level-design-book；备选 unity-2d-workflow
深化：workflows/game.md

## game-animation
关键词：逐帧、精灵图、跑步动画、角色动画、sprite sheet
设计：先关键姿势、重心与接触点，再补间和衣发随动；保持比例、画布、锚点一致。
验收：循环实播；检查脚底漂移、帧间轮廓、透明边缘与引擎切换。
候选：krita-animation；备选 unity-2d-workflow
深化：research/game/animation-feel.md

## game-environment
关键词：场景拆件、模块化场景、平台地形、游戏场景、关卡美术
设计：先定可走层、背景层、遮挡层；统一尺寸、接缝、锚点和碰撞；用明度层级引导。
验收：引擎中拼接、长链、多层和跳跃测试；避免把概念图当碰撞图。
候选：modular-kit-design；备选 unity-spriteshape-samples
深化：research/game/level-design.md

## game-feel
关键词：游戏手感、土狼时间、跳跃缓冲、二段跳、攀爬
设计：按玩家意图设计输入宽容度、重心、反馈与状态连续性；逐个调整参数。
验收：测边缘、连按、落地、墙面和误操作，实机验证。
候选：celeste-forgiveness；备选 unity-2d-techdemos
深化：research/game/animation-feel.md

## game-art
关键词：游戏美术、色彩脚本、手绘游戏、环境叙事、game art
设计：用剪影、形状语法、色彩脚本、空间层次表达情绪；以实机画面而非大图判断。
验收：实际镜头尺寸检查可走层辨识、主角轮廓和章节一致性。
候选：nomada-gris-art；备选 canvas-design
深化：research/game/art-direction.md

## game-unity
关键词：unity导入、unity 2d、sprite导入、sprite atlas、sprite shape
设计：保持现有引擎版本；统一 PPU、pivot、图层、纹理规格和碰撞规则。
验收：先小场景验证导入、渲染、内存、碰撞与操作。
候选：unity-2d-workflow；备选 unity-official-skills
深化：research/game/production.md

## game-audio
关键词：游戏配乐、游戏音效、unity音频、unity audio、game audio
设计：音乐、环境和动作反馈分组；以情绪、节奏及空间组织混音与过渡。
验收：实机试听循环点、场景切换、音量和静音。
候选：unity-audio-mixer
深化：research/game/production.md
