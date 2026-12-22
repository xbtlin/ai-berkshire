# Graphify hook 反复超时，会话内无法修复

- 日期：2026-12-22
- 现象：本次会话中 Graphify PreToolUse hook 多次报 "state, lock or graph validation error" 和 "operation timed out"（对 /home/konuamah/ai-berkshire），graphify-out/ 目录虽存在但 hook 查询 consistently 失败。
- 处理：按规则未阻塞任何工具，全程用 web_search + 本地文件直接做研究；每次失败都在回复中明示。事后可用 `GRAPHIFY_NO_AUTO_REFRESH=1 GRAPHIFY_BACKEND=none GRAPHIFY_HOOK_STRICT=0 /home/konuamah/.local/bin/graphify query ...` 手动验证，或在授权后跑 bootstrap 重建。
- 教训：hook 失败是"披露+绕行"，不是"停工"；但连续超时说明本地 graph 状态可能损坏，值得单独花时间修。
