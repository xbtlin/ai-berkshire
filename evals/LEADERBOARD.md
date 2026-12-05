# AI Berkshire 模型 + Harness 评测排行榜

由 `python3 evals/run_eval.py run` 自动汇总。说明：质量均分（0–100，含 P0 硬伤封顶）、去劣通过率与耗时成本分列展示，不混算。

| 组合标签 | 轨道 / 题数 | 综合均分 | 闭卷 / 开卷 | 去劣通过率 | P0 翻车数 | 深度均分(/40) | 平均耗时 | 裁判模型 | 运行时间 |
|---|---|---:|---|---:|---:|---:|---:|---|---|
| agy-gemini4-hydrogen-skills | pack (4) | **88.9** | 88.9 / — | 4/4 (100%) | 0 | 33.6 | 62.3s | agy:gemini-4-neon-medium | 2026-12-06 03:45 |
| claude-mm-m4-skills | pack (4) | **53.9** | 53.9 / — | 2/4 (50%) | 2 | 26.3 | 180.4s | agy:gemini-4-neon-medium | 2026-12-06 03:29 |
| agy-gemini4-carbon-skills | pack (4) | **46.0** | 46.0 / — | 2/4 (50%) | 2 | 18.5 | 219.5s | agy:gemini-4-neon-medium | 2026-12-06 03:30 |
