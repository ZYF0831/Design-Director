---
name: design-director
description: Default entry to Design Director v1.0 experimental zero-injection execution; legacy research remains available.
---
# Design Director v1.0-experiment · 默认执行入口

- 所有 Agent（含直接读取 main 或裸仓库 URL 的宿主）默认先读 [v1.0 唯一权威执行规则](https://github.com/ZYF0831/Design-Director/blob/rsi-v1-experiment/SKILL.md)，以其最新内容为准；不要默认执行 v0.9 或加载旧任务卡。
- 若无法访问实验分支，按下列最小规则直接执行；不因此退回 v0.9 的默认知识注入。
- 用户显式意图、参考图与项目规范优先；安全、功能、权限和适用无障碍不可豁免。
- 日常任务默认用宿主工具直出；不默认读 registry/research/packets，不增加思考、工具调用或生成次数。仅实际知识缺口或明确研究任务，才按 [v0.9 离线研究规则](workflows/legacy-v0.9-skill.md) 检索。
- 验收实际产出，未实测标 NOT_RUN。当前仅进行 20–30 次真实任务采集试点，不主动灰测、调权、晋级或调用旧 personal_evolve.py。仅在所有者授权、具备持久私有写入权限且实验分支采集脚本可用时，按实验分支 evolution/PILOT.md 调用 scripts/log_exp.py；无权限或不可执行则正常交付，不假装记录。沉默不算满意，同任务复用 ID。不外发、不提交私人数据。
- 资源维护仍按 MAINTENANCE.md；不自动安装、执行或购买外部工具，不自动合并实验代码。默认无公共反馈、额外生成或后台任务。
- 这是所有者指定的默认试点入口，不代表 v1.0 已正式发布或性能已验证。旧资源与 v0.9 研究系统完整保留。
