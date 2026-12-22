# Graphify hook 失败原因与修复（2026-12-22 当天解决）

- 日期：2026-12-22
- 现象：本会话前期 Graphify PreToolUse hook 对 /home/konuamah/ai-berkshire 反复报 "state/lock/validation error"、"operation timed out"、"graph missing; automatic build cooldown active"。
- 根因：项目根的 graphify-out/ 只有子目录 apps/financial-academy 的图，根级 graph.json 缺失；gate state 里该项目上次 bootstrap 失败戳记触发了 300 秒 RETRY_COOLDOWN，冷却期内反复报 "cooldown active"。
- 修复：按钩子文档允许的命令重建根级图——`/usr/bin/python3 -I /home/konuamah/.claude/hooks/graphify-context.py --bootstrap /home/konuamah/ai-berkshire`（输出 "Structural graph complete (code-only)"），随后 `graphify explain` 查询正常、hook 本轮已返回实时图上下文。
- 教训：(1) hook 失败永远"披露+绕行"不阻塞工具；(2) "cooldown active" 不是损坏，是 300s 冷却，等待或手动 bootstrap 即可；(3) graphify-out 里只有子目录图时，根项目查询会失败——bootstrap 根路径才能修复。
