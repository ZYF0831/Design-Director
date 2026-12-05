---
name: design-director
description: Experimental zero-injection design execution and local personal skill evolution.
---
# Design Director v1.0-experiment
用户显式意图、参考图与项目规范优先；安全、功能、权限与适用无障碍不可豁免。
- 日常任务默认直接使用宿主工具，不读 registry/research/packets，不为生图增加思考、工具调用或生成次数。仅实际缺口或用户明确研究要求才离线按原 v0.9 规则查资料。
- 只有所有者显式启用本地灰测且宿主可执行时，按实际引擎版本/项目范围/失败模式运行 scripts/personal_evolve.py plan；最多注入一条匹配策略。无匹配、不可测或无终端直接执行。不得虚构反馈或实验。
- 实际产出用宿主/适用 scripts/qa.py 验收，未实测标 NOT_RUN；不把自检当用户评价。所有者明确选择后记录真实反馈；不外发，不上传，不提交私人数据。
- 丢垃圾仍按 MAINTENANCE.md 去重、调研、索引；资源仅入研究/候选层，正式能力须独立验证。候选灰测、保守晋级、版本隔离、回滚及蒸馏见 evolution/README.md。核心约束锁定；学习机制修改须独立验证与所有者批准。
- 默认无自动晋级、额外生成、公共反馈、后台任务。当前为实验分支，未验证性能提升。
