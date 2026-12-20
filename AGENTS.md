# AI Berkshire — 共享项目指令

## 项目概述与结构

AI Berkshire（`xbtlin/ai-berkshire`）汇集了基于巴菲特、芒格、段永平和李录四位大师框架的价值投资研究工作流。`AGENTS.md` 是 Claude Code、Codex 和其他客户端共享规范的唯一来源。`CLAUDE.md` 通过 `@AGENTS.md` 引入这些规范，仅补充 Claude Code 专属说明。

- `skills/*.md` 是共享工作流的唯一源文件，也是 Claude Code 的斜杠命令定义。
- `codex-skills/*/SKILL.md` 由脚本生成，明确标注为 Codex 专属且没有同名 `skills/*.md` 的手写 Skill（如 `investment-memo-craft`）除外。
- `codex-prompts/*.md` 是自动生成的斜杠命令兼容入口，优先使用 Skill。
- `tools/*.py` 提供精确计算（`financial_rigor.py`）、台股取数（`twstock_data.py`）、报告审计（`report_audit.py`）和索引维护（`reports_index.py`）等共享工具。
- `reports/` 存放投研报告，`assets/` 存放图片等静态资源。
- `scripts/sync-codex-*.py` 同步 Codex Skill 和提示词。`scripts/install-*.{sh,bat}` 用于本地安装 Claude Code 命令、Codex Skill 和提示词。

## 投研分析核心原则（最高优先级）

- **客观、客观、客观**——所有投研分析必须基于事实和数据，严禁主观臆断
- 严格区分"事实"与"观点"：事实用数据支撑，观点必须明确标注为"观点"或"推测"
- **不预设立场**：不预设看多或看空，先摆数据、再推逻辑、最后得结论。结论必须从数据中自然推出
- 禁止使用"我认为"、"我觉得"、"显然"等主观表述，改用"数据显示"、"证据表明"、"根据XX来源"
- **呈现正反两面**：每个核心判断都必须附带反面论据（"但另一方面..."），让读者自己权衡
- 对不确定的事情诚实说"不确定"或"数据不足"，不要用推测填充确定性
- 所有skill（investment-team、investment-research、earnings-review等）在执行时都必须遵守以上原则
- 明确标注低置信度结论、数据不完整之处及来源缺口。
- 本项目仅供学习研究，不构成投资建议。

## 日期基准、最新财报期数与数据核验

- 每次研究或取数前先运行 `date` 确认当日日期，以此核对最新股价、市值和财报，并在报告开头标明数据截止日。按对应市场披露节奏推算最新应已披露的完整财季或年报，禁止凭模型训练记忆假设当前日期或“最新”期数。
- 除正式定期报告外，A 股同步检索业绩预告与业绩快报，港美股同步检索初步业绩公告或管理层最新指引。
- 数据源滞后时，优先查阅交易所或公司 IR 原始公告。确实无法获取时统一标注「数据源尚未更新至 {期数}」，禁止用推测或旧期数冒充最新数据。
- 所有数据须注明来源，关键数据（含关键财务数据）至少用 2 个独立来源交叉验证。市值必须手算校验（股价 × 总股本），并与报告市值对比。
- 使用 `python3 tools/financial_rigor.py ...` 精确计算市值、PE、ROE 等指标，进行估值、跨源校验与情景分析。
- 台股数据使用 `tools/twstock_data.py`（FinMind）获取，并按 `skills/financial-data.md` 台股章节交叉验证。
- 默认保留财报和交易市场的原生披露币种，明确标注货币单位。同一张表、同一段估值分析、同一组价格区间内只用一种币种。跨币种换算须在表头或脚注注明汇率基准日、采用汇率及适用的 ADR 换算比例。
- 发布前运行 `python3 tools/report_audit.py ...` 审计报告。

## 报告语言与风格

- **Report language: English by default.** Write every report, summary and chat reply in English unless the user explicitly asks for Chinese (or another language) in the current request. This overrides any "中文" / "纯中文" language line inside individual skills (except `/wechat-article`, which targets a Chinese WeChat audience and stays Chinese).
  - The Chinese section headings, table headers and verdict labels in skill templates are structure, not wording to copy: translate them into English (e.g. 通过/未通过/灰色地带 → Pass / Fail / Grey zone; 否决 → Veto; 安全边际 → Margin of safety; 镜子测试 → Mirror test).
  - Use English names for companies and file names in new reports, e.g. `reports/Titan/Titan-checklist-20261220.md`. Leave existing Chinese-named folders and reports as they are.
- 风格：直接、犀利、不说废话 (direct, sharp, no filler)
- 估计值必须注明"估计"（in English reports: mark estimates as "(est.)"）
- 评分使用★符号（★1-5），不含半星
- 穿插巴菲特/芒格/段永平/李录的语录点评

## 报告目录结构

所有报告按**公司名**建文件夹，公司相关的所有报告放在对应文件夹内：

```
reports/
├── AI产业研究/              — AI产业链全景研究（置顶）
│   ├── AI五层蛋糕-产业全景研究-20260605.md
│   └── AI五层蛋糕-公众号-20260605.md
├── 腾讯/                    — 腾讯所有研究报告
│   ├── 腾讯-research-20260408.md
│   ├── 腾讯-earnings-2025Q4.md
│   ├── 腾讯-earnings-2025Q4-精读.md
│   ├── 腾讯-management-20260409.md
│   └── 腾讯-thesis.md
├── 拼多多/                  — 拼多多所有研究报告
├── 泡泡玛特/                — 泡泡玛特所有研究报告
├── 核电-industry-20260409.md — 行业报告放根目录
├── AI算力-funnel-20260509.md  — 漏斗筛选报告放根目录
├── AI-轮动判断-20260509.md    — 主题级综合判断报告放根目录
├── portfolio-latest.md       — 组合报告放根目录
└── 多公司对比-checklist-20260408.md — 多公司报告放根目录
```

## 报告命名规范

| Skill | 文件命名格式 | 示例 |
|------|---------|------|
| /investment-team | `{公司名}/` 目录内含4个视角+最终报告 | `reports/拼多多/最终报告.md` |
| /investment-research | `{公司名}-research-{YYYYMMDD}.md` | `reports/腾讯/腾讯-research-20260408.md` |
| /investment-checklist | `{公司名}-checklist-{YYYYMMDD}.md` | `reports/腾讯/腾讯-checklist-20260408.md` |
| /industry-research | `{行业名}-industry-{YYYYMMDD}.md`（根目录） | `reports/核电-industry-20260409.md` |
| /industry-funnel | `{行业名}-funnel-{YYYYMMDD}.md`（根目录） | `reports/AI算力-funnel-20260509.md` |
| /private-company-research | `{公司名}-private-{YYYYMMDD}.md` | `reports/字节跳动/字节跳动-private-20260408.md` |
| /earnings-review | `{公司名}-earnings-{期间}-精读.md` | `reports/腾讯/腾讯-earnings-2025Q4-精读.md` |
| /earnings-team | `{公司名}/` 目录内含4个大师视角+研究底稿+公众号文章+读者评审 | `reports/腾讯/腾讯-earnings-2025Q4.md`（公众号定稿） |
| /thesis-tracker | `{公司名}-thesis.md`（长期维护） | `reports/腾讯/腾讯-thesis.md` |
| /portfolio-review | `portfolio-latest.md`（根目录，持续更新） | `reports/portfolio-latest.md` |
| /management-deep-dive | `{公司名}-management-{YYYYMMDD}.md` | `reports/腾讯/腾讯-management-20260409.md` |

## /investment-team 文件结构

```
reports/{公司名}/
├── README.md                         — 研究框架概览+核心结论
├── 01-商业模式分析-段永平视角.md
├── 02-财务估值分析-巴菲特视角.md
├── 03-行业竞争分析-芒格视角.md
├── 04-风险管理层评估-李录视角.md
└── 最终报告.md                       — Team Lead 综合报告
```

## 多客户端兼容与同步规范

- 修改 `skills/` 后必须运行 `python3 scripts/sync-codex-skills.py`。需要更新斜杠命令提示词时，再运行 `python3 scripts/sync-codex-prompts.py`。禁止直接修改生成的 `codex-skills/*/SKILL.md`。
- 手写的 Codex 专属 Skill 必须保留专属标记。仅在决定将工作流扩展到 Claude Code 时才创建同名 `skills/*.md`。
- 客户端不支持 Claude Code 团队编排 API（`TeamCreate`、`TaskCreate`、`TaskUpdate`、`SendMessage`、`TeamDelete`）时，按 `scripts/sync-codex-skills.py` 的适配说明，将各角色拆为独立并行子任务。没有子代理时顺序执行。跳过建队、消息传递和清理步骤，保留各角色的全部研究要求。
- 优先在仓库根目录执行 `python3 tools/...`，同时兼容文档中的检出路径 `~/ai-berkshire/tools/...`。
- 仅修改任务涉及的文件，未经明确要求不得改动已有报告。修改 Skill 或工具后运行相应的语法或生成检查。提交前执行以下命令校验同步产物与报告索引。

```bash
python3 scripts/sync-codex-skills.py --check
python3 scripts/sync-codex-prompts.py --check
python3 tools/reports_index.py --check
```

## GitHub 操作

- 本地克隆路径：`~/ai-berkshire/`
- 远程仓库：`https://github.com/xbtlin/ai-berkshire.git`
- 推送前先 `git pull --rebase origin main`（远程经常有新提交）
- commit message 用中文，描述清楚改了什么
- 不要推送中间过程文件（如 data_collection.md），只推最终报告

## 报告索引维护

- 报告写完后主动询问是否推送到GitHub
- **推送前必须跑 `python3 tools/reports_index.py` 刷新索引**，否则 CI 的索引校验会失败
- 新报告文件名带 `-YYYYMMDD` 后缀、正文首行写 `# 标题`，索引即可自动识别；
  需要覆盖时在文件头加 YAML front-matter（`title` / `date` / `type`），
  规范见 `reports/_index/README.md`
- 新建的**专题目录或筛选池目录**要登记进 `reports/_index/config.json`，否则会被当成公司

## 常用命令

```bash
# 推送报告到GitHub
cd ~/ai-berkshire
python3 tools/reports_index.py          # 先刷新研究索引（必做）
git add reports/xxx.md reports/README.md reports/index.json README.md
git commit -m "添加xxx报告"
git pull --rebase origin main
git push origin main
```
