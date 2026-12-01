# 硬检使用（按需，不是默认读取）
真实成品先测量再判断。脚本退出码 0 = 本次所测项 PASS，1 = FAIL，2 = NOT_RUN（证据不足或格式不支持）；不能从未测项推断通过。宿主已有更可靠工具优先，禁止为检测安装未知依赖。不要把脚本 PASS 当完整审美通过。

## 网页
用实际浏览器在目标桌面/移动端宽度采集 document.documentElement.clientWidth 与 scrollWidth；检查真正正文和操作文本的计算字号、字重、前景及其**最终不透明、纯色背景**（透明叠层需先正确合成）。将实测值写 metrics.json，不能把设计稿目标值当实测。普通文本对比度 4.5:1、大文本 3:1；字号 24 CSS px 或 18.6667px 且粗体（700）。渐变、图片背景、半透明无法可靠取样、未测控件记入 unmeasured，需宿主实际检查。
```json
{"viewports":[{"name":"mobile","width":390,"scrollWidth":390}],"contrast":[{"name":"example","foreground":"#222222","background":"#FFFFFF","font_px":16,"weight":400}],"unmeasured":[]}
```
上例为输入格式演示，不是实际测试数据。python scripts/qa.py web metrics.json。溢出允许 1px 测量误差；有意横向滚动区须实际局部检查；不能以整页通过替代内部组件检查。
参考： https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html

## PNG 序列/精灵图
python scripts/qa.py png frames --width 512 --height 512 --count 12
如契约要求外圈 2px 全透明，再加 --clear-border 2；只支持非隔行 8-bit RGBA PNG、单图最多 800 万像素。它检测透明留边内非零 Alpha，不等于自动识别所有轮廓杂边；应保留实际播放、接触点、锚点、轮廓等验收。精灵图单张检查整体尺寸；分格/pivot 由引擎或实际切片工具验收。

## PPTX
python scripts/qa.py pptx deck.pptx --slides 10 --max-chars 180 --max-explicit-fonts 3
阈值是示例，按用户/项目要求设定，不强制所有 PPT 统一。统计 slide XML 非空白字符及显式字体名，不包含母版/主题继承及嵌图文字；不能证明无文字溢出。需实际逐页渲染、检查字体替换和投影可读性。
