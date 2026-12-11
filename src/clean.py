import pandas as pd

SENTINELS = (-1,)
WESM_FLOOR = -10000.0


def coerce_types(df: pd.DataFrame) -> pd.DataFrame:
    """Convert timestamp and price columns using errors='coerce'.

    Deliberately uses errors='coerce' rather than crashing so unparseable
    values (such as trailing EOF summary rows in IEMOP CSVs) become NaN
    and can be counted and reported transparently.
    """
    out = df.copy()
    for col in ("RUN_TIME", "TIME_INTERVAL"):
        out[col] = pd.to_datetime(out[col], errors="coerce")
    out["MARGINAL_PRICE"] = pd.to_numeric(out["MARGINAL_PRICE"], errors="coerce")
    return out


def flag_sentinel(df: pd.DataFrame, sentinels: tuple[float, ...] = SENTINELS) -> pd.DataFrame:
    """Flag placeholder prices and replace them with NaN.

    WESM exports use -1 when no valid marginal price was set; leaving
    sentinels in would artificially pull regional means downward.
    """
    out = df.copy()
    out["price_was_sentinel"] = out["MARGINAL_PRICE"].isin(sentinels)
    out.loc[out["price_was_sentinel"], "MARGINAL_PRICE"] = float("nan")
    return out


def add_time_features(df: pd.DataFrame) -> pd.DataFrame:
    """Extract calendar date and interval-ending hour from TIME_INTERVAL."""
    out = df.copy()
    out["date"] = out["TIME_INTERVAL"].dt.date
    out["hour"] = out["TIME_INTERVAL"].dt.hour
    return out


def drop_unusable(df: pd.DataFrame, subset: list[str]) -> tuple[pd.DataFrame, int]:
    """Drop rows missing any column in `subset` and return (cleaned_df, n_dropped).

    Deliberately avoids a bare df.dropna() so unrelated columns (like trailing
    unnamed columns from extra commas) do not discard valid price rows.
    """
    before = len(df)
    out = df.dropna(subset=subset).copy()
    return out, before - len(out)
