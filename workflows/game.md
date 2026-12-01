# 游戏专项工作流（按需阅读）
适用于二维与三维游戏。先确认引擎、现有版本、目标平台、玩法、输入和交付物。严格区分白盒、概念图、最终资产、可运行关卡。不要默认游戏 UI 是网页 UI，不将浏览器工具套进 Unity/Godot。

## 快速选专项
| 任务 | 资料 |
|---|---|
| 美术指导、角色造型 | research/game/art-direction.md |
| 关卡、环境、机制与叙事 | research/game/level-design.md |
| 逐帧、骨骼、游戏手感 | research/game/animation-feel.md |
| 引擎、资产、灯光、音频、验收 | research/game/production.md |

优先项目现有设计文档和工程；需要第三方资源时只查对应专项（上述文件列出候选 ID），通过 search.py --research ID 取单条。无终端可直接读对应文档和 indexes/game.json。标准任务不全量阅读游戏索引与全部研究笔记。Unity 官方 Skill 集合仅按所需能力核对子入口；社区 Unity MCP 仅经授权并备份后使用。不得为采用资源而迁移引擎或改写现有玩法。
流程：玩法目标/艺术方向 → 可玩白盒（测量移动及关卡尺度）→ 一段代表性纵切片 → 模块资产与动画制作 → 引擎集成 → 试玩与性能/无障碍检查 → 批量扩展。
游戏验收应实际运行；概念图和静态预览不能证明碰撞、手感或帧率正确。无运行环境时明确未验证。

## 游戏开发 Agent Skills（按需）

需要实现代码、玩法、资产导入或发布时，先检索 `python scripts/search.py --task game --query gamedev- --limit 15`，或用 `--show gamedev-agent-skills` 取得完整目录。针对具体能力可查 `--show gamedev-platformer` 等，确认适配后用 `python scripts/fetch.py get gamedev-platformer` 获取单项。其他引擎和玩法从上游完整目录按需定位。先用项目现有引擎和规范，不因技能迁移技术栈；不全量安装、不自动执行脚本、下载后核对依赖及版本。上游报告的测试不替代项目运行验收。

完整源码级调研见 [79 项逐项报告](../research/resources/gamedev-agent-skills.md)。所有上游技能可用 `python scripts/search.py --research gamedev-技能原名` 精确查询；其中 15 项为已注册直接下载候选，其余从固定源码链接核验并按需选择，未注册项不直接传给 fetch.py。报告记录作者评测边界及静态核查，不代表已安装或实测。
