# editorial-tools · 资源逐项调研

核查日期：2026-12-02。来源级文本研究；“可复用规则”为原创应用建议，不等于来源逐字规范；未安装、运行、观看动画或对照成品。每条保留官方入口或替代证据。权限和版本以实际使用时为准。

## fontshare
来源：https://www.fontshare.com/about  
证据：官方检索摘要/首页仅 JS  
用途：ITF 免费字体服务  
可复用规则：以实际样文测试标题、正文、数字、字重、中文和回退字体，再选字体。  
限制：免费不等于所有字体可再分发；未核对具体字体许可。

## fonts-in-use
来源：https://fontsinuse.com/  
证据：官方首页  
用途：独立字体使用档案  
可复用规则：按字体、主题及媒介检索真实应用，比较字号、字重与图文关系。  
限制：本轮首页正文已取得，但未逐个审阅案例或字体许可。

## behance-editorial
来源：https://www.behance.net/galleries/graphic-design/editorial  
证据：官方检索摘要/正文受限  
用途：画册、杂志与编辑设计作品  
可复用规则：先选与文档体量和用途相同的作品，分析母版与跨页节奏。  
限制：直接打开 403；未审阅具体项目，作品不是可自由复制的素材。

## the-brand-identity
来源：https://the-brandidentity.com/  
证据：官方首页  
用途：品牌与平面项目案例、商店  
可复用规则：从品牌叙事抽象可重复的视觉规则，考察跨媒介一致性。  
限制：公开文章与付费模板分开；不复刻品牌资产。

## bpo
来源：https://bpando.org/design-reviews-editorial-design/  
证据：官方分类页  
用途：编辑设计评论与品牌案例  
可复用规则：结合案例文字了解设计决策，而不只记录风格形容词。  
限制：未逐篇读文章和看图；不复刻作品。

## design-reviewed
来源：https://designreviewed.com/  
证据：官方首页  
用途：图形设计历史档案  
可复用规则：按时期、媒介和设计思想检索，从历史案例提取网格与视觉语言。  
限制：档案访问权限与引用方式另查，不默认图片可商用。

## the-grid-system
来源：https://www.thegridsystem.org/archive/  
证据：官方档案页  
用途：网格、排版和相关历史资源  
可复用规则：为交付物定义页边距、栏间距、对齐及母版变化，用实际内容试排。  
限制：未实际操作网格工具；不要把网格套成唯一版式。

## its-nice-that
来源：https://www.itsnicethat.com/  
证据：官方首页  
用途：多领域创意作品与行业文章  
可复用规则：按插画、平面、摄影等领域查找有内容关联的视觉母题。  
限制：未逐个研究作品；原作者权利保留。

## pentagram-publications
来源：https://www.pentagram.com/publications  
证据：官方分类页  
用途：专业出版物与编辑设计案例  
可复用规则：借鉴贯穿封面、目录、章节和正文的统一视觉原则。  
限制：具体案例见已有 editorial.md；不复制原图形或工艺。

## typst
来源：https://typst.app/docs/  
证据：官方文档  
用途：文档排版、模板、公式及引用  
可复用规则：需要长文档时分离内容和样式，统一章节、编号、页眉及引用。  
限制：检查本地字体、嵌入、公式和输出兼容；不生成可编辑 PPT。

## pagedjs
来源：https://pagedjs.org/  
证据：官方首页  
用途：HTML 到分页印刷 PDF  
可复用规则：以打印 CSS 定义页面尺寸、分页和页边距，再检查实际 PDF。  
限制：浏览器打印行为、页码及字体需实测。

## weasyprint
来源：https://doc.courtbouillon.org/weasyprint/stable/  
证据：官方文档  
用途：HTML/CSS 文档排版与 PDF  
可复用规则：需要结构化报告时用页面样式而非网页截图，逐页验收。  
限制：不是完整 JS 浏览器；系统依赖、CSS 支持与字体须核对。

## reportlab
来源：https://docs.reportlab.com/  
证据：官方文档  
用途：程序化 PDF、图形与文档布局  
可复用规则：图表和精确版式可用绘制接口，长正文优先可分页流式组件。  
限制：CJK 字体、换行、跨页表格、嵌入与可选中文本须实测。

## react-pdf-renderer
来源：https://react-pdf.org/  
证据：官方首页  
用途：浏览器/服务端 React PDF renderer  
可复用规则：在已有 React 应用中构建文档组件、页面样式与字体管理。  
限制：是 @react-pdf/renderer，不是 PDF.js 查看器；样式非浏览器完整 CSS。

## noto-cjk
来源：https://github.com/notofonts/noto-cjk  
证据：官方仓库  
用途：CJK 字体家族  
可复用规则：选择符合简/繁体中文、日语或韩语的地区字形，测试输出及嵌入。  
限制：核对具体字体文件许可和格式；不上传字体文件到本知识库。
