---
title: GSE观察名单-20261222
date: 2026-12-22
type: 观察名单
---

# GSE（加纳证交所）观察名单 — 2026-12-22

**状态：仅追踪，不买入**（用户决定：市场流动性/成熟度不足，不做深研；与 RFIL/MEI 同为 watchlist）
**数据来源**：tools/gse_data.py + gse_liquidity.py 实时调用（免费GSE-API），as_of 2026-12-22 13:36 UTC
**参考报告**：GSE全市场扫描-20261222.md、GSE加纳股市-市场研究-20261222.md
**免责声明**：仅供学习研究，不构成投资建议

## 追踪名单（A/B级流动性 + 有公开基本面信号）

| 代码 | 公司 | 价格 GH₵ | 市值 GH₵B | 流动性 | 关键信号（2026公开数据） | 复查触发点 |
|---|---|---|---|---|---|---|
| GSE:MTNGH | Scancom/MTN Ghana | 6.54 | 86.6 | **A** | 9M PAT +43% (7.8B)；PE≈13x；股息率~7-9%毛额；占全市场股息77%；分拆MMFL | 年报(FY26 2027春)；季度股息；5G频谱投资回报 |
| GSE:GCB | GCB Bank | 43.0 | 11.4 | C | 9M PAT 2.63B +39%；ROE 25%；NPL 4.8% vs 行业15.7%；CAR 14.6%；PE≈3.4x | NPL/CAR 趋势；派息恢复；CAR回升>16% |
| GSE:FBG | Fidelity Bank | 10.47 | 8.2 | **B** | 2026 YTD +238% | 回调后估值合理再看 |
| GSE:FML | Fan Milk | 10.81 | 1.3 | **B** | 9M利润+200% | 利润持续性；分红政策 |
| GSE:SCB | StanChart Ghana | 69.87 | 9.4 | D(今日) | 股息率~11.5%；1年+114.9% | 流动性恢复 + 估值 |
| GSE:EGH | Ecobank Ghana | 34.0 | 11.0 | D(今日) | 泛非银行龙头之一 | 同上 |

**明确不追踪**：其余 ~25 只 D 级（多日零成交）——价格"暂稳"不等于可交易。

## 每月检查动作（自动化）

```bash
python3 tools/gse_data.py index            # GSE-CI
python3 tools/gse_liquidity.py all         # 流动性分级+集中度
python3 tools/gse_data.py quote MTNGH       # 头部行情+市值验算
```

## 红线（出现即重新评估是否建仓）

1. GSE-CI 月跌幅 >15% 或连续3月负收益 → 市场系统性风险，暂停一切
2. MTNGH 成交占比进一步集中（>85%）→ 市场深度恶化
3. 任一追踪名单流动性降到 D 级连续5个交易日 → 移出名单
4. BoG 再大幅降息（T-bill <8%）→ 股票相对吸引力上升，可重新评估建仓
5. cedi 单月贬值 >5% → 美元侧(VOO/GOOGL)仓位相对升值，检查组合平衡

## 用户判断摘录（2026-12-22）

"the ghanaian market isnt sophisticated at all" —— 认可：流动性集中、小盘零成交、免费数据无历史，均支持"只追踪不建仓"的决定。
