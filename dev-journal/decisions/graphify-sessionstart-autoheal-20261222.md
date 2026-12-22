# 决策：Graphify 长期修复——SessionStart 自动健康检查钩子

- 日期：2026-12-22
- 根因（当天已修复一次）：项目根缺 graphify-out/graph.json 时，gate state 记录失败戳记并进入 300s 冷却，整段会话反复报 "graph missing; cooldown active"/超时，且不会自动重建。
- 长期方案：在 `~/.claude/settings.json` 的 SessionStart 增加命令钩子 `/usr/bin/python3 -I ~/.claude/hooks/graphify-health.py`（timeout 180s）。该脚本：
  - 扫描 PROJECTS 列表 + `~/projects/*` 下带 marker（.git 等）的项目根；
  - 若 `graphify-out/graph.json` 缺失或为空，用 sanctioned 命令 `graphify-context.py --bootstrap <root>` 重建（单项目单会话最多一次，超时 120s）；
  - 跳过 >50k 文件的巨型仓库；全部动作写入 `~/.claude/graphify-gate-state/health.log`；
  - 仍遵守"plan/read-only 不建图"——bootstrap 命令本身在计划模式下会拒绝，钩子不会绕过。
- 验证：`jq -e` 校验 settings.json、`echo '{}' |` 管道测试脚本均通过；手动跑脚本对 ~/projects 下缺图项目（engineering-framework、pureivy）成功建图。
- 新项目加到 PROJECTS 列表或放进 ~/projects 即自动纳入。
- 相关：dev-journal/discoveries/graphify-hook-timeouts-20261222.md（当日根因分析）
