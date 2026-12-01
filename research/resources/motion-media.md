# motion-media · 资源逐项调研

核查日期：2026-12-02。来源级文本研究；“可复用规则”为原创应用建议，不等于来源逐字规范；未安装、运行、观看动画或对照成品。每条保留官方入口或替代证据。权限和版本以实际使用时为准。

## motion
来源：https://motion.dev/docs/react  
证据：官方文档  
用途：React 动画、手势、布局与滚动  
可复用规则：优先明确状态关系、弹簧/缓动和中断策略；按需选择 API。  
限制：普通 CSS 足够时不引入；检查 reduced motion 与性能。

## transitions-dev
来源：https://github.com/Jakubantalik/transitions.dev  
证据：官方仓库  
用途：界面转场与动效 Skill  
可复用规则：从目标状态和交互触发选过渡方式，保持一致节奏与可打断。  
限制：示例不是直接适用于所有界面；入口未运行测试。

## scrolltide-ai-studio
来源：https://github.com/scrolltide/ai-studio-skill  
证据：官方仓库  
用途：滚动影片、视差及路径动画技能  
可复用规则：选一个叙事模式并先做关键滚动位置检查，再验证桌面和手机。  
限制：免费技能不等于模板库开放；案例/素材另有许可；下载脚本不自动执行。

## animejs-easing-editor
来源：https://animejs.com/easing-editor/  
证据：官方编辑器文本  
用途：弹簧/缓动预览与 CSS/JS 导出  
可复用规则：调节曲线时固定距离和时长对照，记录实际用途和导出格式。  
限制：未操作交互预览，CSS 与 JS 表达并非始终等价。

## cubic-bezier
来源：https://cubic-bezier.com/  
证据：官方编辑器文本  
用途：CSS 贝塞尔编辑和比较  
可复用规则：使用四控制参数记录曲线并比较同一时长的运动。  
限制：不需要为调曲线安装额外库；不能表示所有物理弹簧。

## dithercn
来源：https://dithercn.dev/.well-known/agent-skills/dithercn/SKILL.md  
证据：具体 SKILL 文本  
用途：React/shadcn 有序抖动引擎  
可复用规则：按主题色与明度函数构建纹理，控制分辨率和背景对比。  
限制：只安装所需引擎或组件；核验版本、性能、可访问性和许可。

## scroll-shaders
来源：https://scrollshaders.com/  
证据：官方首页  
用途：WebGL 着色器背景及静态/视频素材  
可复用规则：需要流体、粒子、网格等背景时选一种视觉效果，提供静态降级。  
限制：收费素材与再分发限制按具体许可核对；未实际运行。

## openmotion
来源：https://github.com/nexu-io/openmotion  
证据：官方仓库  
用途：参考影片转可编辑品牌视频工程  
可复用规则：先提取镜头、图层、时间与品牌约束，再选择合适参考和输出格式。  
限制：不复制第三方受保护素材；安装、模型权限、费用及输出须实测。

## video-shotcraft
来源：https://github.com/Vincentwei1021/video-shotcraft  
证据：官方仓库  
用途：产品宣传片、Remotion 镜头设计  
可复用规则：先写分镜和镜头任务，协调节奏、转场与声音；先渲染短预览。  
限制：根目录技能按需读取；预览和剪辑导出未测试。

## iart-motion-skills
来源：https://github.com/iart-ai/motion-skills  
证据：官方仓库  
用途：动效、讲解、数据与 WebGL 技能集合  
可复用规则：根据视频类型选一个专项包，先明确叙事和视觉结构。  
限制：不全量安装；具体子技能、引擎与授权另查。

## bang-motion
来源：https://github.com/bangtutorial/bang-motion  
证据：官方仓库  
用途：单 HTML 浏览器动效与讲解  
可复用规则：需要轻量片头或短动画时先做时间轴，明确是否需最终视频编码。  
限制：单 HTML 不等于 MP4；录制与输出方案另核。

## brag
来源：https://github.com/latent-spaces/brag  
证据：官方仓库  
用途：已有项目发布短片  
可复用规则：以真实功能和核心卖点作短片内容，使用授权截图和素材。  
限制：核对仓库中的具体入口与依赖；不虚构产品能力。

## manimgx
来源：https://github.com/academa-labs/manimgx  
证据：官方仓库  
用途：数学和科学讲解、GPU 动画  
可复用规则：先核对公式与解释顺序，再用镜头组织关系和变化。  
限制：运行时及 Manim API 兼容性、GPU、输出仍未实测。

## effectcraft
来源：https://github.com/storytold/effectcraft  
证据：官方仓库  
用途：Rust 动效与合成  
可复用规则：已有合成需求且现有引擎不足时做小样，测试导入、轨道和导出。  
限制：实验性候选；不因宣传替换成熟工作流。

## hyperframes
来源：https://github.com/heygen-com/hyperframes  
证据：官方仓库  
用途：HTML 视频编辑与 MP4 渲染  
可复用规则：先确定帧率、尺寸、时轴及素材，按短片预览检查后再全量输出。  
限制：浏览器、编码器及音画同步未实测。

## raea
来源：https://github.com/shinyobjectz/raea  
证据：官方仓库  
用途：本地 GPU 渲染视频、动效、3D 和游戏  
可复用规则：仅硬件、操作系统、项目结构适配时做最小样例验证。  
限制：React/TS 与 Rust/Bevy 管线需确认兼容；未验证性能。

## gemini-demolab
来源：https://github.com/google-gemini/demolab  
证据：官方仓库  
用途：Gemini 演示技能、提示词和脚本  
可复用规则：仅明确相关演示任务时挑所需示例，先读结构和依赖。  
限制：不自动执行演示脚本或调用外部模型。

## gemini-skills
来源：https://github.com/google-gemini/gemini-skills  
证据：官方仓库  
用途：Gemini API、SDK 与 Agent 技能  
可复用规则：当任务明确采用 Gemini 服务时选择具体接口技能。  
限制：需确认账号、凭据、模型、价格及数据授权。

## gemini-api-cli
来源：https://github.com/google-gemini/gemini-api-cli  
证据：官方仓库  
用途：实验性 Gemini API CLI  
可复用规则：需要模型生成或分析媒体时先核对输入输出格式与模型能力。  
限制：实验性；不可假设免费，不上传私有素材或暴露凭据。

## tone-js
来源：https://tonejs.github.io/  
证据：官方首页  
用途：浏览器互动音乐及合成器  
可复用规则：用 transport 管理统一时间线、事件与音色，控制音量和停止行为。  
限制：需用户触发音频；游戏引擎原生声音优先；不复制受保护音乐。
