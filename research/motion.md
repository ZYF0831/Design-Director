# 动效与滚动叙事预调研
核查日期：2026-12-02。文字案例/文档分析，尚未播放动画或执行代码。

## MOT-01：以滚动进度控制一个明确的叙事变量（scrolltide）
来源：https://www.scrolltide.co/templates
证据：模板目录文字；Threshold、Apogee、AeroForce 等案例条目。
来源事实：目录展示将滚动映射到影片进度、相机位置或二维帧序列与三维物件组合等做法；这些示例属于付费案例。
迁移：先确定唯一主叙事线，再将章节锚点映射到画面状态。用原始自有素材和简单 CSS/Canvas 原型检验可读性，然后才决定 WebGL 或帧序列；保证文字和主行动不依赖动画才能出现。
限制：未读取付费提示词或素材；不得复制模板。移动端内存、解码和首屏加载需实测。

## MOT-02：动效应服从内容，而非增加所有元素的运动（codrops）
来源：https://tympanus.net/codrops/2026/06/23/podium-building-a-website-where-running-becomes-storytelling/
证据：检索摘要；正文打开返回 403，证据有限。
来源事实：Podium 案例摘要提及 ScrollTrigger、Flip，以及给内容保留空间的设计思路。
迁移：对运动主题可先把内容节奏分成少数章节，选择有叙事意义的转场，静止阅读区保持清晰。按当前框架和资产能力选择实现。
限制：不宣称看过网站、运行过示例或掌握具体技术细节；需要进一步使用时重新打开原文。

## MOT-03：先确定反馈类型，再挑动画效果（60fps-design）
来源：https://60fps.design/shots/filter
证据：公开分类页。
迁移：直接操控关注动作与对象的同步；状态改变关注因果和完成反馈；装饰动画仅在不妨碍任务时选用。先做初态、终态、打断及降级，再考虑弹簧、变形、粒子。不要用视觉延迟阻止连续操作。
限制：未实测动画。原生 iOS 交互不能无条件移植到 Web。

## MOT-04：减少动效偏好是独立的设计路径（motion）
来源：https://motion.dev/docs/react-accessibility 与 https://motion.dev/docs/react-use-reduced-motion
证据：官方开发文档。
来源事实：Motion 提供全局 reduced motion 配置与按组件判断用户偏好的机制。
迁移：有明显空间位移、视差或持续运动时提供静态或低运动替代；保留必要状态反馈，功能不依赖动画结束。先用宿主既有能力，React 项目采用 Motion 时查当前 API。
限制：其他框架实现不同；最终用真实浏览器及减少动效系统设置验收。
