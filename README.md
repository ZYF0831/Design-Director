# Design Director · v1.0 默认试点入口

所有 AI 默认读取根目录 [SKILL.md](SKILL.md)，再遵循 [v1.0-experiment 权威规则](https://github.com/ZYF0831/Design-Director/blob/rsi-v1-experiment/SKILL.md)。默认直出、按实际缺口查资料；不默认运行 v0.9 的任务卡调度。main 保留研究库，实验代码仍在独立分支，未经验证不宣称提升。

## v0.9 离线研究与兼容说明（非默认执行流程）
面向 AI Agent 的跨媒介设计知识库，提供轻量知识调度、设计指导、Skill/MCP/插件按需获取、质量验收及交付前的匿名化使用反馈。243 个正式资源（其中 220 个 registry.resources 直接条目，23 个独立目录条目）+ 1 个独立参考入口，308 条研究映射，41 张任务卡覆盖 19 领域。

维护本仓库先读 [AGENTS.md](AGENTS.md) 与 [STATE.md](STATE.md)；日常设计按根目录 [SKILL.md](SKILL.md) 转入 v1.0 默认试点，不加载维护上下文。

## 按需离线研究（v0.9）
仅有实际知识缺口或明确研究任务时，读取 [v0.9 研究规则](workflows/legacy-v0.9-skill.md)。支持 Codex、Claude Code、Antigravity 等具备终端的 Agent；无终端或不能运行 Python 时，读取 packets/ 对应领域 Markdown 的相关一节。不默认读取整个注册表、研究报告或 Skill。
```bash
python scripts/task.py "二维手绘游戏角色跑步动画"
python scripts/task.py "给游戏做展示官网"
python scripts/task.py "制作毕业答辩PPT" --level 2
```
Python 3.9+ 标准库，无新增依赖、无外部 API。仓库路径以实际克隆位置为准。单卡含 DO / DON'T / 硬检 / 自检 / 条件 TOOL；复合任务最多附一张短约束卡。优先项目现有 DESIGN.md、宿主和技术栈。
- 基础理论：[20个按需模块](research/foundations/README.md)，L2 按任务卡深化。
- 原完整检索：`python scripts/search.py --task game --query 逐帧 --limit 1`；`--show ID`、`--research ID`。
- 按需缓存：`python scripts/fetch.py get ID`（仅核验入口及许可后；不执行代码，显式 --refresh 更新）。
- 成品硬检：[workflows/hard-checks.md](workflows/hard-checks.md)。程序 PASS 只适用于实测项目，审美仍须实际预览。
- 维护：[MAINTENANCE.md](MAINTENANCE.md)、[RATING.md](RATING.md)、[research/README.md](research/README.md)。入库逐项研究；`python scripts/validate.py` 做离线一致性及路由检查。修改卡片用 --rebuild-packets；修改分类用 search.py --rebuild --check。
- 历史更新：[CHANGELOG.md](CHANGELOG.md)。人类展示 index.html / Pages 冻结，不纳入日常维护；默认无运行负担。
现有评级为初评；90% 降耗、一次通过率与成品审美仍须真实对照测试。
