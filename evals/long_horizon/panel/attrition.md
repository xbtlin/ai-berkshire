# 为什么十年后缺了利润？六个定向复核案例

**先查披露，再判断经济事件。** RadioShack 和 Twitter 的终期都没有匹配到 10-K，前者申请破产保护，后者被收购。Peabody 重组后披露了盈利，Chesapeake 重组后披露了亏损。仅凭是否匹配到记录，无法判断企业成败。

这是额外挑选的人工挑战集，供复核数据提取与盲评流程使用。六例不计入抽样审计的 50 家，不新增计分行，也不用于估计总体事件比例。基期金额为当年披露的归母损益，单位为百万美元。每个公司名链接到基期年报，事件链接仅供事后核验，不能提供给预测者。

| 基期公司及 SEC 编号（CIK） | 财年窗口 | 基期利润 | 中途发生了什么 | 终期应如何处理 |
|---|---|---:|---|---|
| [RadioShack](https://www.sec.gov/Archives/edgar/data/96289/000009628914000005/form10k123113.htm) · 96289 | 2013 → 2023 | −400.2 | [2015-02-05 提交第 11 章破产保护申请](https://www.sec.gov/Archives/edgar/data/96289/000119312515044358/d870535d8k.htm) | `no_filing`，无法用申请日期推算十年后亏损额。 |
| [SunEdison](https://www.sec.gov/Archives/edgar/data/945436/000094543615000049/suned-exhibit13x12312014.htm) · 945436 | 2014 → 2024 | −1,180.4 | [2016-04-21 宣布申请第 11 章重组](https://www.sec.gov/Archives/edgar/data/945436/000119312516559806/d185590dex991.htm) | `no_filing`，保留缺失，不能借用同名或相近名称企业的数据。 |
| [Dean Foods](https://www.sec.gov/Archives/edgar/data/931336/000093133615000006/df-20141231x10k.htm) · 931336 | 2014 → 2024 | −20.296 | [2019-11-12 申请破产保护](https://www.sec.gov/Archives/edgar/data/931336/000110465919062024/tm1922535-1_8k.htm)，[2020 年向六位买方出售几乎全部资产](https://www.sec.gov/Archives/edgar/data/931336/000095010320009197/dp127803_8k.htm) | `no_filing`，不把买方利润或资产售价当作终期利润。 |
| [Twitter](https://www.sec.gov/Archives/edgar/data/1418091/000156459015001159/twtr-10k_20141231.htm) · 1418091 | 2014 → 2024 | −577.820 | [2022-10-27 合并完成，成为收购方的全资子公司](https://www.sec.gov/Archives/edgar/data/1418091/000119312522272772/d411753d8k.htm) | `no_filing`，保留收购事件，不能据此标记破产或亏损。 |
| [Peabody Energy](https://www.sec.gov/Archives/edgar/data/1064728/000106472815000021/btu-20141231x10k.htm) · 1064728 | 2014 → 2024 | −787.0 | [2017-04-03 完成第 11 章重组](https://www.sec.gov/Archives/edgar/data/1064728/000106472817000032/btu8k20170410.htm) | `missing_profit`。[2024 年合并净利 403.5，扣除非控股权益 32.6 后普通股股东净利 370.9](https://www.sec.gov/Archives/edgar/data/1064728/000106472825000018/btu-20241231.htm)。严格口径未命中 `NetIncomeLoss`，保留人工核验值，禁止替换评分标签。 |
| [Chesapeake Energy](https://www.sec.gov/Archives/edgar/data/895126/000089512615000076/chk-20141231_10k.htm) · 895126 | 2014 → 2024 | 1,917 | [2021-02-09 完成重组](https://www.sec.gov/Archives/edgar/data/895126/000089512621000033/ex9922021-02x09pr.htm)，2024 年与 Southwestern 合并后改名 Expand Energy | `matched`。[同一 CIK 报告 2024 年净亏损 714](https://www.sec.gov/Archives/edgar/data/895126/000089512625000021/exe-20241231.htm)。按报告主体读取 −714，同时标明合并范围变化。 |

## 如何复核

按 [build.py](build.py) 的说明从 SEC 季度归档重建完整候选表，以表中 CIK 和起始财年查找唯一一行。核对 `profit`（美元）、`status` 和 `target_profit`。前五例的终期数值应为空，最后一例应为 −714,000,000 美元。

- `no_filing` 只说明在目标财年次年第一季度的归档内未找到同 CIK 的 10-K。超期申报、并购、私有化和破产都可能导致缺失。
- `missing_profit` 要回看年报行名与 XBRL 标签。扩大口径时需先制定适用于全部公司的规则，再重新构建整组数据。
- `matched` 只说明申报主体与取数字段匹配。同一 CIK 不能证明主营业务、合并范围和原股东权益连续。统计盈利预测时，另报可评分覆盖率，并保留未匹配样本的去向。缺失值既不补零，也不直接记作亏损或预测失败。
