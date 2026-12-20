#!/usr/bin/env python3
"""Adjusted NSE price history, read from btag's price store (btag_app/data/nse/bhavcopy/eq_daily.parquet).

    from india_prices import load_prices, UnknownSymbol
    prices = load_prices(["TITAN", "INFY"])   # ONE read of the store (None = every symbol)
    prices["TITAN"]             -> DataFrame, one row per trading day, oldest first: every store column (date, symbol,
                                   series, isin, open .. close, prev_close, volume, turnover, trades, ca_factor,
                                   ca_suspect, adj_factor, adj_open .. adj_close) plus jump
    prices.get("XYZ")           -> the same, or None
    prices.last_close("TITAN")  -> raw close of the latest row (₹)
    prices.asof                 -> latest trading date in the whole store
    prices.missing              -> requested symbols with no rows

What the store already does (btag.data.nse_bhavcopy.adjust): back-adjusts splits, bonuses and consolidations from
NSE's corporate-action list and from price gaps, across ISIN changes and halts, and demergers; flags `ca_suspect`
on big moves no action explains. This module adds only `jump`: an adjusted close moving below 0.6x or above 1.5x in
a day on a row not already ca_suspect. Long-run returns spanning a ca_suspect or jump row are unreliable.

Series: EQ, plus BE / BZ (trade-for-trade and restricted segments) on days without an EQ row, so a stock moved to BE
keeps a current price. Errors: UnknownSymbol (a KeyError) for a symbol with no rows; StoreMissing (FileNotFoundError)
when the store is not found. Nothing here exits the program.
"""
from __future__ import annotations

import os
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parents[1]
SERIES = ("EQ", "BE", "BZ")
JUMP_LOW, JUMP_HIGH = 0.6, 1.5


class UnknownSymbol(KeyError):
    pass


class StoreMissing(FileNotFoundError):
    pass


def data_dir() -> Path:
    """btag's NSE data folder: $INDIA_NSE_DATA, else the path in local/india_nse_data_path.txt, else ../btag_app/data/nse."""
    env = os.environ.get("INDIA_NSE_DATA")
    if env:
        return Path(env).expanduser()
    f = REPO / "local" / "india_nse_data_path.txt"
    if f.exists():
        return Path(f.read_text().strip()).expanduser()
    return REPO.parent / "btag_app" / "data" / "nse"


def store_path() -> Path:
    p = data_dir() / "bhavcopy" / "eq_daily.parquet"
    if not p.exists():
        raise StoreMissing(f"NSE price store not found: {p}\nSet INDIA_NSE_DATA to btag_app/data/nse, or write that "
                           "path into local/india_nse_data_path.txt.")
    return p


class Prices:
    def __init__(self, frames: dict[str, pd.DataFrame], asof: pd.Timestamp, missing: list[str]):
        self._frames, self.asof, self.missing = frames, asof, missing

    def __getitem__(self, symbol: str) -> pd.DataFrame:
        try:
            return self._frames[symbol.upper()]
        except KeyError:
            raise UnknownSymbol(f"No rows for {symbol.upper()} in the NSE price store. Check the NSE symbol "
                                "(e.g. TITAN, HDFCBANK).") from None

    def get(self, symbol: str) -> pd.DataFrame | None:
        return self._frames.get(symbol.upper())

    def __contains__(self, symbol: str) -> bool:
        return symbol.upper() in self._frames

    def __iter__(self):
        return iter(self._frames)

    def __len__(self) -> int:
        return len(self._frames)

    def last_close(self, symbol: str) -> float:
        return float(self[symbol]["close"].iloc[-1])


def _history(g: pd.DataFrame) -> pd.DataFrame:
    g = g.assign(_rank=g["series"].map({s: i for i, s in enumerate(SERIES)}))
    g = g.sort_values(["date", "_rank"]).drop_duplicates("date").drop(columns="_rank").reset_index(drop=True)
    r = g["adj_close"] / g["adj_close"].shift(1)
    g["jump"] = ((r < JUMP_LOW) | (r > JUMP_HIGH)) & ~g["ca_suspect"]
    return g


def load_prices(symbols=None, path: Path | None = None) -> Prices:
    """Read the store once for `symbols` (an iterable of NSE symbols; None = all) and split it per symbol."""
    p = path or store_path()
    want = None if symbols is None else sorted({s.upper() for s in symbols})
    filters = [("series", "in", list(SERIES))] + ([("symbol", "in", want)] if want is not None else [])
    df = pd.read_parquet(p, filters=filters)
    asof = pd.read_parquet(p, columns=["date"])["date"].max()
    frames = {s: _history(g) for s, g in df.groupby("symbol", sort=False)}
    missing = [] if want is None else [s for s in want if s not in frames]
    return Prices(frames, asof, missing)
