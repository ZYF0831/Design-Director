# Design Director v0.9
面向 AI Agent 的跨媒介设计知识库。目标：极低额外消耗、精准调用、审美与一次通过率。208 个正式资源 + 独立参考入口，273 条研究映射，23 张任务卡覆盖 13 领域。

## 使用（只读总控）
读取 [SKILL.md](SKILL.md) 并遵循。支持 Codex、Claude Code、Antigravity 等具备终端的 Agent；无终端或不能运行 Python 时，读取 packets/ 对应领域 Markdown 的相关一节。不默认读取整个注册表、研究报告或 Skill。
```bash
python scripts/task.py "二维手绘游戏角色跑步动画"
python scripts/task.py "给游戏做展示官网"
python scripts/task.py "制作毕业答辩PPT" --level 2
```
Python 3.9+ 标准库，无新增依赖、无外部 API。仓库路径以实际克隆位置为准。单卡含 DO / DON'T / 硬检 / 自检 / 条件 TOOL；复合任务最多附一张短约束卡。优先项目现有 DESIGN.md、宿主和技术栈。
- 原完整检索：`python scripts/search.py --task game --query 逐帧 --limit 1`；`--show ID`、`--research ID`。
- 按需缓存：`python scripts/fetch.py get ID`（仅核验入口及许可后；不执行代码，显式 --refresh 更新）。
- 成品硬检：[workflows/hard-checks.md](workflows/hard-checks.md)。程序 PASS 只适用于实测项目，审美仍须实际预览。
- 反馈：[FEEDBACK.md](FEEDBACK.md)：默认生成一条不超过512字节的匿名化任务指标；可随时拒绝。仅接收端已部署、且使用者或组织事先授权时自动外发，不含原稿、身份或持久设备ID；无需逐任务确认，不阻塞交付。当前接收端未部署（endpoint=null）。
- 维护：[MAINTENANCE.md](MAINTENANCE.md)、[RATING.md](RATING.md)、[research/README.md](research/README.md)。入库逐项研究；`python scripts/validate.py` 做离线一致性及路由检查。修改卡片用 --rebuild-packets；修改分类用 search.py --rebuild --check。
- 历史更新：[CHANGELOG.md](CHANGELOG.md)。人类展示 index.html / Pages 冻结，不纳入日常维护；默认无运行负担。
现有评级为初评；90% 降耗、一次通过率与成品审美仍须真实对照测试。
