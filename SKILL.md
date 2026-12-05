---
name: design-director
description: Experimental zero-injection design execution and local personal skill evolution.
---
# Design Director v1.0-experiment
用户显式意图、参考图与项目规范优先；安全、功能、权限与适用无障碍不可豁免。
- 日常任务默认直接使用宿主工具，不读 registry/research/packets，不为生图增加思考、工具调用或生成次数。仅实际缺口或用户明确研究要求才离线按原 v0.9 规则查资料。
- 当前只做20–30次真实任务采集，不主动灰测、不调权、不晋级；旧 personal_evolve.py 冻结为历史实验原型，不调用。
- 实际产出用宿主/适用 scripts/qa.py 验收，未实测标 NOT_RUN。所有者启用采集后，有持久本地权限的宿主于任务结束调用 scripts/log_exp.py，首次按 evolution/PILOT.md 配置；正负/选择/未知均如实记录，沉默不算满意，同任务复用 ID。不外发、不提交私人数据；无权限则正常交付，不假装记录。
- 丢垃圾仍按 MAINTENANCE.md 去重、调研、索引；资源仅入研究/候选层，正式能力须独立验证。候选灰测、保守晋级、版本隔离、回滚及蒸馏见 evolution/README.md。核心约束锁定；学习机制修改须独立验证与所有者批准。
- 默认无自动晋级、额外生成、公共反馈、后台任务。当前为实验分支，未验证性能提升。
