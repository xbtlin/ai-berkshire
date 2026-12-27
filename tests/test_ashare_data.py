#!/usr/bin/env python3
"""ashare_data.py 回归测试.

覆盖已修复的缺陷：

  BUG 1  curl 可执行文件路径硬编码
         _curl() 写死 "/usr/bin/curl"，这是 macOS/Linux 布局。Windows 10+
         自带的是 C:\\Windows\\System32\\curl.exe，Git Bash 则在
         /mingw64/bin/curl，两者都不在 /usr/bin，于是 subprocess 抛
         FileNotFoundError —— quote / financials / valuation / search
         **四个子命令全部不可用**，A 股取数在 Windows 上整体失效。

         同目录的 morningstar_fair_value.py 与 stock_screener.py 本就用
         PATH 解析裸 "curl"，twstock_data.py 用 stdlib urllib，只有本文件
         是异类。修复即对齐它们。

  BUG 2  Windows 控制台 GBK 编码崩溃
         cmd_quote() 在股票代码查无结果时打印 "❌ 未找到股票"，U+274C 不在
         GBK 码表内，抛 UnicodeEncodeError 直接退出——与 financial_rigor.py
         / report_audit.py 已修复的是同一族缺陷：崩的恰是报错路径本身。
         （该缺陷已由上游 #103 的 _force_utf8_stdio 修复，这里只补回归测试。）

另外锁定腾讯 ~ 分隔行情协议的字段下标（含 issue #70 的 47/48 位语义），
避免上游字段漂移后静默解析出错位数据。

本文件全部离线运行，不依赖网络。

运行：  python tests/test_ashare_data.py
"""

import io
import os
import shutil
import subprocess
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools'))

import ashare_data as A  # noqa: E402


# 2026-08-18 09:43 云铝股份(sz000807) 腾讯行情真实响应快照
_QQ_000807 = (
    'v_sz000807="51~云铝股份~000807~26.52~26.71~26.43~102898~50713~52183~'
    '26.51~7~26.50~249~26.49~96~26.48~211~26.47~67~26.52~221~26.53~73~'
    '26.54~59~26.55~52~26.56~57~~20260818094357~-0.19~-0.71~26.84~26.41~'
    '26.52/102898/273968192~102898~27397~0.30~10.60~~26.84~26.41~1.61~'
    '919.69~919.70~2.68~29.38~24.04~1.76~168~26.63~6.39~15.19~~~1.59~'
    '27396.8192~0.0000~0~   A~GP-A~-18.30~-2.61~2.64~24.35~21.57~37.85~'
    '16.40~1.92~5.32~-8.96~3467921101~3467957405~15.38~12.27~3467921101~'
    '~~59.56~-0.53~~CNY~0~~26.41~897~";'
)


class TestCurlResolution(unittest.TestCase):
    """BUG 1：curl 必须按 PATH 解析，不得硬编码 /usr/bin/curl。"""

    @unittest.skipIf(shutil.which("curl") is None,
                     "PATH 中没有 curl，跳过真实可执行文件探测")
    def test_resolves_to_an_existing_executable(self):
        exe = A._curl_bin()
        self.assertTrue(os.path.exists(exe),
                        f"_curl_bin() 返回了不存在的路径: {exe}")

    def test_does_not_hardcode_usr_bin_curl(self):
        """源码中不应再出现写死的 /usr/bin/curl。"""
        src = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           '..', 'tools', 'ashare_data.py')
        with open(src, encoding='utf-8') as fh:
            body = fh.read()
        # 允许在注释/文档里提及该路径，但不得作为 subprocess 参数出现
        self.assertNotIn('["/usr/bin/curl"', body)
        self.assertNotIn("['/usr/bin/curl'", body)

    def test_missing_curl_raises_readable_error(self):
        """curl 确实缺失时，报可读的 ConnectionError，而非裸 FileNotFoundError。"""
        with mock.patch.object(A.shutil, 'which', return_value=None):
            with self.assertRaises(ConnectionError) as ctx:
                A._curl_bin()
        self.assertIn('curl', str(ctx.exception))

    def test_curl_invoked_via_resolved_path(self):
        """_curl() 应把 _curl_bin() 的结果作为 argv[0] 传给 subprocess。

        mock 掉 shutil.which，PATH 中没有 curl 的环境本测试同样成立。
        """
        fake = mock.Mock(returncode=0, stdout=b'ok')
        with mock.patch.object(A.shutil, 'which', return_value='/mocked/curl') as which, \
             mock.patch.object(A.subprocess, 'run', return_value=fake) as run:
            A._curl('https://example.invalid/q=sz000807')
        which.assert_called_once_with('curl')
        argv = run.call_args[0][0]
        self.assertEqual(argv[0], '/mocked/curl')
        self.assertIn('--noproxy', argv)  # 绕过系统代理的行为不得丢失


class TestGbkConsoleSurvival(unittest.TestCase):
    """BUG 2：GBK 控制台下打印 ❌ 不得崩溃。"""

    def _run_snippet(self, snippet):
        env = dict(os.environ)
        env['PYTHONIOENCODING'] = 'gbk'
        env.pop('PYTHONUTF8', None)
        tools = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools')
        return subprocess.run([sys.executable, '-c', snippet],
                              capture_output=True, env=env, cwd=tools)

    def test_cross_mark_survives_gbk_console(self):
        proc = self._run_snippet(
            'import ashare_data as A; A._force_utf8_stdio();'
            ' print("\\u274c \\u672a\\u627e\\u5230\\u80a1\\u7968 999999")'
        )
        self.assertEqual(proc.returncode, 0,
                         f"GBK 控制台下打印 ❌ 崩溃了: {proc.stderr.decode('utf-8', 'replace')}")
        self.assertIn('\u274c', proc.stdout.decode('utf-8', 'replace'))

    def test_baseline_without_fix_would_crash(self):
        """对照组：不调用 _force_utf8_stdio 时确实会崩——证明该修复非空操作。"""
        proc = self._run_snippet('print("\\u274c")')
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn('UnicodeEncodeError', proc.stderr.decode('utf-8', 'replace'))


class TestQqCodeMapping(unittest.TestCase):
    """交易所前缀映射。"""

    def test_shanghai(self):
        self.assertEqual(A._qq_code('600519'), 'sh600519')

    def test_shenzhen_main_board(self):
        self.assertEqual(A._qq_code('000807'), 'sz000807')

    def test_chinext(self):
        self.assertEqual(A._qq_code('300750'), 'sz300750')

    def test_beijing(self):
        self.assertEqual(A._qq_code('831010'), 'bj831010')

    def test_strips_suffix(self):
        self.assertEqual(A._qq_code('000807.SZ'), 'sz000807')
        self.assertEqual(A._qq_code('600519.SH'), 'sh600519')


class TestParseQqQuote(unittest.TestCase):
    """锁定腾讯 ~ 分隔协议的字段下标，防上游漂移后静默错位。"""

    def setUp(self):
        self.d = A._parse_qq_quote(_QQ_000807)

    def test_identity_fields(self):
        self.assertEqual(self.d['name'], '云铝股份')
        self.assertEqual(self.d['code'], '000807')

    def test_price_fields(self):
        self.assertEqual(self.d['price'], '26.52')
        self.assertEqual(self.d['prev_close'], '26.71')
        self.assertEqual(self.d['open'], '26.43')
        self.assertEqual(self.d['high'], '26.84')
        self.assertEqual(self.d['low'], '26.41')

    def test_negative_change_keeps_sign(self):
        """跌幅必须保留负号——符号丢失是本仓库刚修过的一类缺陷。"""
        self.assertEqual(self.d['change_amt'], '-0.19')
        self.assertEqual(self.d['change_pct'], '-0.71')

    def test_valuation_fields(self):
        self.assertEqual(self.d['market_cap'], '919.70')   # 总市值(亿)
        self.assertEqual(self.d['float_cap'], '919.69')    # 流通市值(亿)
        self.assertEqual(self.d['pe'], '10.60')
        self.assertEqual(self.d['pb'], '2.68')

    def test_field_47_48_are_limit_prices_not_52w(self):
        """issue #70：47/48 位是当日涨跌停价，不是 52 周高低。"""
        self.assertEqual(self.d['limit_up'], '29.38')
        self.assertEqual(self.d['limit_down'], '24.04')
        # 该快照的 52 周高低实为 37.85 / 16.40，不得与涨跌停价混淆
        self.assertNotEqual(self.d['limit_up'], '37.85')

    def test_market_cap_reconciles_with_shares(self):
        """市值自洽：股价 × 总股本 = 报告总市值，精确到行情披露的两位小数。

        快照里 3,467,921,101 是半年报期初无限售条件股份数（流通口径），
        总股本是 3,467,957,405。用总股本并按两位小数核对，误用流通股本
        （对应 919.69 对 919.70）时本测试会失败。
        来源：云铝股份 2026 年半年报第 38 页。
        """
        self.assertEqual(self.d['turnover_rate'], '0.30')
        self.assertEqual(self.d['total_shares'], '3467957405')
        calc_yi = round(26.52 * int(self.d['total_shares']) / 1e8, 2)
        self.assertEqual(calc_yi, float(self.d['market_cap']))

    def test_garbage_input_returns_empty(self):
        self.assertEqual(A._parse_qq_quote('v_sz000807="";'), {})
        self.assertEqual(A._parse_qq_quote('no quotes here'), {})


class TestMarketCapCheck(unittest.TestCase):
    def valuation(self, raw):
        with mock.patch.object(A, '_curl', return_value=raw), \
             mock.patch.object(A, '_fetch_52w', return_value=('-', '-')), \
             mock.patch('sys.stdout', new_callable=io.StringIO) as out:
            A.cmd_valuation('000807')
        return out.getvalue()

    def test_actual_shares_not_backsolved_from_cap(self):
        output = self.valuation(_QQ_000807)
        self.assertIn('✅ 一致', output)
        self.assertIn('同源验算', output)
        self.assertIn('3467957405 股', output)
        for wrong in ('91.97', '9197.00', '919.69'):
            with self.subTest(cap=wrong):
                output = self.valuation(_QQ_000807.replace('~919.70~', f'~{wrong}~'))
                self.assertIn('不一致', output)
                self.assertIn('3467957405 股', output)
                self.assertNotIn('✅', output)

    def test_invalid_inputs_do_not_pass(self):
        for idx, values in ((73, ('', '0', '-1', '0.30', 'NaN')),
                            (45, ('', '0', '-', 'NaN', 'Infinity')),
                            (3, ('', '-1', '0', 'N/A'))):
            for value in values:
                with self.subTest(field=idx, value=value):
                    fields = _QQ_000807.split('~')
                    fields[idx] = value
                    output = self.valuation('~'.join(fields))
                    self.assertIn('无法核验', output)
                    self.assertNotIn('✅', output)

    def test_short_or_unverified_quote_keeps_price(self):
        for raw in ('~'.join(_QQ_000807.split('~')[:73]) + '";',
                    _QQ_000807.replace('~GP-A~', '~ETF~'),
                    _QQ_000807.replace('v_sz', 'v_bj')):
            data = A._parse_qq_quote(raw)
            self.assertEqual(data['price'], '26.52')
            self.assertEqual(data['total_shares'], '-')
            self.assertIn('无法核验', A._market_cap_check(data))

    def test_rounding_at_half_of_last_display_unit(self):
        data = dict(price='1', total_shares='100500000', market_cap='1.00')
        self.assertIn('✅ 一致', A._market_cap_check(data))
        data['total_shares'] = '100500001'
        self.assertIn('不一致', A._market_cap_check(data))

    def test_shanghai_and_chinext_field_positions(self):
        # 2026-12-25 腾讯行情，仅保留校验所需字段。
        for market, kind, code, price, shares, cap in (
            ('sh', 'GP-A', '601318', '54.93', '18107641995', '9946.53'),
            ('sz', 'GP-A-CYB', '300750', '206.40', '4627249686', '9550.64'),
        ):
            fields = [''] * 74
            fields[2], fields[3], fields[45], fields[61], fields[73] = code, price, cap, kind, shares
            raw = f'v_{market}{code}="{"~".join(fields)}";'
            self.assertIn('✅ 一致', A._market_cap_check(A._parse_qq_quote(raw)))


if __name__ == '__main__':
    unittest.main(verbosity=2)
