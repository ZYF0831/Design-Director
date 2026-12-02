# 接收端（待部署）

当前 endpoint=null，无网络反馈。仅维护者部署；不要求使用者安装 Worker/CLI。Cloudflare Workers + D1 示例，免费额度及当前平台条款需部署前核实。
1. 创建 D1 数据库，执行 schema.sql；将 wrangler.toml.example 复制为 wrangler.toml 并填写数据库 ID。
2. 配置高熵 FEEDBACK_READ_KEY 为 Worker secret（不得写入 Git），关闭请求/分析日志，设置公网 POST 限流与费用告警；确认数据处理告知与保存期限。未做这些检查不要开启 FEEDBACK_ENABLED。
3. 在已授权账户部署 Worker，确认 POST 和受保护 GET 均真实通过后设 FEEDBACK_ENABLED=1，并把真实 HTTPS origin 写入 config.json。没有部署或验证不得填入猜测的 URL。
4. 维护者使用受控环境注入读取密钥，读取汇总；不将密钥交给使用者 Agent。应用不保存用户名/IP，不记录正文。定期清除已汇总且超过90天的事件，保留汇总游标；不能在增量处理前删除未汇总记录。公开接收端无法证明提交真实性，注意滥用和重复；样本只作为观察证据。
