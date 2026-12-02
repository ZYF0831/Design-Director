# 印刷、出版与印前生产
核查日期：2026-12-03；基础综合，非成品实测。仅按缺口选读。

依据：Adobe 印刷标记及 PDF 输出（https://helpx.adobe.com/illustrator/desktop/save-and-export/export-files-to-different-formats/pdf-marks-bleeds-and-color-output-options.html）；ICC（https://www.color.org/faqs/；https://registry.color.org/profile-registry/）；W3C CLREQ；已有 research/editorial.md。
## 基础体系
成品尺寸与出血不同，安全区内保护正文；页面盒（TrimBox/BleedBox/MediaBox）和装订、拼版、页序有实际生产含义。像素图有效 PPI 由原像素和放置物理尺寸决定，矢量边缘与像素分辨率不同；不把300 dpi当所有媒介的强制值。RGB/CMYK/专色按印厂设备、纸张和目标 ICC 确认，PDF/X 版本按供应商要求。胶印、数字印刷、丝印、柔印等适用批量/材质不同；纸张克重、厚度、纹向、涂布、白度及后道影响装订与色彩。
## 工作流
向印厂确认成品、页数、装订、出血、纸张、工艺、色彩配置、PDF版本和总墨量；不要预设统一3mm或固定CMYK配置。建立版心与母版、基线、标题/图注/页码规范，试排实际内容。连续跨页考虑书脊/订口；折页、小册子版数、书脊宽由实际纸张和厂方计算。编辑文字层保持可编辑及搜索；按授权嵌入字体，转曲仅在交付明确要求时另存，避免整份论文图像化。刀版、专色、压痕、烫印与UV独立处理，防错误印刷；透明度、叠印、套印和黑色文字由实际输出检查。
## 验收
用预检工具核查页数、尺寸、出血、字体、缺字、有效分辨率、颜色配置、分色、透明、叠印及链接；逐页看孤行、图注、跨页对齐、编号和可读性。核对实物纸样、折叠/装订和打样色。交付源文件与厂方接受的 PDF、必要工艺版；只有印厂确认和打样验证才能称生产就绪。
