# 角色逐帧动画理论与生成 · 逐项调研

核查日期：2026-12-02。来源级研究，区别全文、摘要及目录。所有实践建议均为本库原创迁移规则，不复制教材插图；未生成视频或执行工具。

## williams-survival-kit
名称：Richard Williams · The Animator’s Survival Kit  
调研日期：2026-12-02  
来源：https://books.google.com/books/about/The_Animator_s_Survival_Kit.html?id=w1ADDQAAQBAJ；补充：https://library.cca.edu/bib/61978  
证据与状态：部分核查；教材目录/馆藏目录；未读全书  
资源类型与设计领域：理论/教学参考；game motion  
来源事实：经典教材系统讨论 timing、spacing、关键姿势、行走、奔跑、跳跃、重量与错位随动。  
调研发现与调用：动作先用极值姿态与节拍构建，再增加 breakdown；用逐帧位移与弧线控制重量。  
不适用、成本、许可、安全与兼容：图书需合法获取，不能将目录当正文；不把示例帧数当硬约束。  
评级：S 初评，E0，实测分空；未运行。  
待核：完整合法正文及适用性；实际生成、动画播放与引擎结果。

## animation-mentor-principles
名称：Animation Mentor · 12 Principles  
调研日期：2026-12-02  
来源：https://www.animationmentor.com/blog/tutorial-12-principles-of-animation/  
证据与状态：部分核查；专业动画教学文章正文；未看完整视频  
资源类型与设计领域：理论/教学参考；game motion graphic  
来源事实：十二原则把预备、挤压拉伸、演出、姿态、弧线、节奏、随动、夸张、扎实造型和吸引力联系起来。  
调研发现与调用：先解决剪影、表演目标、重量和关键姿势，次要运动支持主动作；夸张服从画风。  
不适用、成本、许可、安全与兼容：3D 示范可迁移原理但不能照搬参数；不声称验证 AI 产出。  
评级：S 初评，E0，实测分空；未运行。  
待核：实际生成、动画播放与引擎结果。

## animation-mentor-spacing
名称：Animation Mentor · Timing & Spacing  
调研日期：2026-12-02  
来源：https://www.animationmentor.com/blog/Slow-in-and-slow-out-the-12-basic-principles-of-animation/  
证据与状态：部分核查；专业动画教学文章正文  
资源类型与设计领域：理论/教学参考；game motion  
来源事实：Timing 指事件发生与持续的时间，Spacing 指相邻姿势的位移；弧线和间距应检查屏幕中的实际身体部位。  
调研发现与调用：先锁定动作时长及关键事件，再以不同位移分布表达加速、减速、停顿、撞击和回弹；不要把均匀插帧当自然。  
不适用、成本、许可、安全与兼容：缓入缓出并非每段必须；撞击可以突停；未看完整视频。  
评级：S 初评，E0，实测分空；未运行。  
待核：实际生成、动画播放与引擎结果。

## animation-mentor-run
名称：Animation Mentor · Dynamic Run Cycles  
调研日期：2026-12-02  
来源：https://www.animationmentor.com/blog/animating-dynamic-run-cycles/  
证据与状态：部分核查；专业动画教学文章正文；未看完整视频  
资源类型与设计领域：理论/教学参考；game motion  
来源事实：奔跑需要清晰交替步态、承重压缩、经过姿势与蹬地；常规跑步存在腾空，躯干和头部可以错位。  
调研发现与调用：画两次对侧接触及中间压低、经过、蹬离、腾空；轻盈来自适当的步频、压力变化和相位差，而非锁死躯干。  
不适用、成本、许可、安全与兼容：适用于常规空中跑步；有贴地跑例外。不要镜像非对称服饰或将正常腾空误判为跳跃。  
评级：S 初评，E0，实测分空；未运行。  
待核：实际生成、动画播放与引擎结果。

## animation-mentor-overlap
名称：Animation Mentor · Overlap and Follow-through  
调研日期：2026-12-02  
来源：https://www.animationmentor.com/blog/tutorial-animate-overlap-and-follow-through/  
证据与状态：部分核查；专业动画教学文章正文；未看完整视频  
资源类型与设计领域：理论/教学参考；game motion  
来源事实：主身体领先；附属物分段拖曳，主体停止后余势仍可持续。轮廓与负空间需避免纠缠。  
调研发现与调用：把发根、发梢、围巾根部、末端和披风的响应错开，按材质重量调整振幅、延迟与衰减；先主动作后附属物。  
不适用、成本、许可、安全与兼容：延迟不固定为一两帧；依据帧率、材质与节奏，禁止过度漂浮或刚性整体摆动。  
评级：S 初评，E0，实测分空；未运行。  
待核：实际生成、动画播放与引擎结果。

## uci-animation-principles
名称：UC Irvine · Animation Principles  
调研日期：2026-12-02  
来源：https://ics.uci.edu/~fowlkes/class/ics162/exercises/animation_principles.html  
证据与状态：部分核查；大学公开课程正文  
资源类型与设计领域：理论/教学参考；game motion  
来源事实：弧线、缓入缓出、预备、错位随动与关键姿势规划；先规划可读动作，再选择逐帧顺序法或 pose-to-pose。  
调研发现与调用：AI 生成前确定动作极值及路径；让关键动作有前因后果，避免机械直线及同相运动。  
不适用、成本、许可、安全与兼容：页面示例视频未逐个播放；教学材料不等于完整动画课程。  
评级：A 初评，E0，实测分空；未运行。  
待核：实际生成、动画播放与引擎结果。

## monmouth-walk-cycle
名称：Monmouth · Walk Cycle  
调研日期：2026-12-02  
来源：https://animation.monmouth.edu/instruct/animation/walk-cycle/  
证据与状态：部分核查；大学公开教学正文  
资源类型与设计领域：理论/教学参考；game motion  
来源事实：以接触、压低、经过、推离组织走路，原地周期首尾同相；预览不包含重复的终点帧。  
调研发现与调用：统一根点，左右脚交替；输出周期采用半开区间，避免重复首尾造成卡顿。  
不适用、成本、许可、安全与兼容：页面部分步频换算不一致，按实际周期重新计算，不引用其具体帧数作规范；走路模型不能直接套跑步。  
评级：A 初评，E0，实测分空；未运行。  
待核：实际生成、动画播放与引擎结果。

## running-biomechanics
名称：Running biomechanics · synthesis  
调研日期：2026-12-02  
来源：https://www.tandfonline.com/doi/full/10.1080/14763141.2021.1873411；补充：https://pmc.ncbi.nlm.nih.gov/articles/PMC8323463/  
证据与状态：部分核查；研究综述检索摘要；未完整读正文  
资源类型与设计领域：理论/教学参考；game motion  
来源事实：常规跑步支撑中段身体质心偏低，腾空阶段偏高；不同跑姿存在不同支撑和腾空比例。  
调研发现与调用：用支撑压缩与蹬离回弹的逻辑安排重心；以足部接触和质心趋势判断步态，风格化角色无需严格复制人体数值。  
不适用、成本、许可、安全与兼容：另有贴地跑研究报告无腾空的跑法，不能用单一标准否决所有风格。非医学指导。  
评级：A 初评，E0，实测分空；未运行。  
待核：完整合法正文及适用性；实际生成、动画播放与引擎结果。

## prok-sprite-animation
名称：ProkStudio · Sprite Animation  
调研日期：2026-12-02  
来源：https://github.com/ProkStudio/skills/blob/main/skills/game/2d/sprite-animation/SKILL.md  
证据与状态：部分核查；上游 SKILL.md 正文；附属文件未读  
资源类型与设计领域：Skill 参考；game motion  
来源事实：按帧预算规划动作、先极值姿态、逐帧时长、附属运动、原生尺度试玩、统一 pivot。  
调研发现与调用：只在需要动作模板或导出细节时读取；游戏输入及时响应，动画可随后完成，不用冗长预备阻断控制。  
不适用、成本、许可、安全与兼容：上游帧数、延迟只为候选；许可证及 references 仍需确认，不自动安装/执行。  
评级：A 初评，E0，实测分空；未运行。  
待核：实际生成、动画播放与引擎结果。

## google-flow-video
名称：Google Flow · 视频生成  
调研日期：2026-12-02  
来源：https://support.google.com/flow/answer/16353334?hl=en-0；补充：https://support.google.com/flow/answer/16352836?hl=en  
证据与状态：部分核查；Google 官方生成说明与模型功能正文  
资源类型与设计领域：工具/官方文档；game motion video  
来源事实：参考素材、首尾帧等控制取决于模型；纯色参考、相互一致的图文引导有助于生成。  
调研发现与调用：已有 Flow 时以固定角色参考和动作节拍生成短视频，镜头锁定，生成完整多周期供筛选；先低成本动作测试，成功后做最终分辨率。  
不适用、成本、许可、安全与兼容：模型、时长、额度随版本和订阅变化；首尾图一致不保证运动速度或相位连续，未实际生成。  
评级：S 初评，E0，实测分空；未运行。  
待核：实际生成、动画播放与引擎结果。

## ffmpeg-animation-frames
名称：FFmpeg · 帧提取与色键  
调研日期：2026-12-02  
来源：https://www.ffmpeg.org/ffmpeg-filters.html  
证据与状态：部分核查；官方滤镜文档检索摘要  
资源类型与设计领域：工具/官方文档；game motion video  
来源事实：fps、colorkey/chromakey 等支持视频帧率转换与色键透明处理。  
调研发现与调用：先选完整动作周期再按设计节奏抽帧；需要时做透明背景和去溢色，对照原参考修正边缘。  
不适用、成本、许可、安全与兼容：重采样可能丢失动作极值；色键不能保证去除全部杂边，颜色冲突须换背景；执行前检查本地工具版本，未运行。  
评级：A 初评，E0，实测分空；未运行。  
待核：完整合法正文及适用性；实际生成、动画播放与引擎结果。
