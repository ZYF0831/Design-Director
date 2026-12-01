# 游戏资产与引擎生产
依据：Unity 官方 Skills / 2D Workflow / Samples / Audio Mixer、Coplay MCP、Kenney、Game Accessibility Guidelines、Godot Sprite Animation。
- 引擎：识别版本、包版本、渲染管线、输入系统和现有工程约定。Unity 官方技能目录先选具体任务；社区 MCP 不默认启动，修改前备份并限制范围。
- 2D 资产：约定画布、透明背景、PPU、pivot、文件命名、纹理过滤、压缩、最大纹理尺寸和材质。保留可编辑源稿，运行时导出文件与碰撞几何分离；按同场景/同角色规划 Atlas，实际测内存和批次。
- 地形：规则网格考虑 Tilemap；自由曲线考虑 Sprite Shape；不规则独立图形用 SpriteRenderer。按功能层设置 Sorting Layers/Groups，碰撞层与渲染层分开。灯光与 shader 先验证可走层辨识度与目标硬件性能。
- 音频：原生 Audio Mixer 分组音乐、环境与反馈；按区域/状态设混音和渐变。循环点与拍点同步另设计，试听场景切换与静音行为。不把 Web Audio 库当默认 Unity 音频方案。
- 占位素材可用逐包核对 CC0 的 Kenney；最终艺术方向统一，不把原型素材直接定为最终作品。第三方许可逐项保留。
- 测试：可运行纵切片验证输入、状态机、碰撞、镜头、画面层次、音量、保存恢复、帧耗时和内存；对不同屏幕、手柄/键盘、颜色辨识、文字可读性及减弱运动设置进行检查。未具备引擎环境时明确仅做设计/静态检查。
- Godot 只在已有 Godot 项目时使用其对应文档，不迁移其他引擎。
