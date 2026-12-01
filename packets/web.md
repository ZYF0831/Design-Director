# web · 任务知识包

只读最相关一节；DON'T 为默认审美约束，明确风格可覆盖，安全/可用性不可覆盖。工具仅缺口触发。

## web
关键词：网页、网站、landing page、前端、website
DO：先定视觉主张；用标题比例、留白、网格与一处主焦点建立识别；不要堆卡片和无意义渐变。
DON'T：禁无目的渐变、玻璃拟态、等宽卡片堆砌。
硬检：实测溢出、文字对比度（qa web）。
自检：首屏主行动明确；手机与桌面各预览一次。
TOOL：新视觉方案缺口 -> frontend-design
备选（非同时加载）：refero-styles
深化：research/web.md

## web-scroll
关键词：滚动叙事、视差滚动、电影感网页、scroll storytelling、scroll animation
DO：一条主叙事线；滚动只控制有意义的画面变量；保持静态内容可用。
DON'T：禁滚动劫持、长空白、动效遮挡主要信息。
硬检：实测溢出、对比度（qa web）；原生查性能。
自检：首屏/手机/减少动效下内容完整。
TOOL：需滚动叙事实现 -> scrolltide-ai-studio
备选（非同时加载）：codrops
深化：research/motion.md

## web-react
关键词：react组件、react component、shadcn、tailwind组件
DO：沿用现有 token 和组件；先语义状态，再样式；不要叠加新库。
DON'T：禁无理由叠加组件库、不可访问自制控件。
硬检：实测溢出、对比度（qa web）；运行项目测试。
自检：键盘、响应式、错误和焦点逐项检查。
TOOL：需 React 组件 -> shadcn
备选（非同时加载）：radix
深化：research/ui-ux.md
