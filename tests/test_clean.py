import pandas as pd
from src.clean import coerce_types, flag_sentinel, add_time_features, drop_unusable


def make_fixture() -> pd.DataFrame:
    """Five-row hand-built fixture covering normal, sentinel, negative, and bad rows."""
    return pd.DataFrame(
        [
            {
                "RUN_TIME": "12/10/2026",
                "MKT_TYPE": "RTD",
                "TIME_INTERVAL": "12/10/2026 12:05:00 AM",
                "REGION_NAME": "CVIS",
                "RESOURCE_NAME": "08PEDC_U01",
                "RESOURCE_TYPE": "G",
                "COMMODITY_TYPE": "En",
                "MARGINAL_PRICE": "4730",
            },
            {
                "RUN_TIME": "12/10/2026",
                "MKT_TYPE": "RTD",
                "TIME_INTERVAL": "12/10/2026 12:05:00 AM",
                "REGION_NAME": "CMIN",
                "RESOURCE_NAME": "13DCPP_U01",
                "RESOURCE_TYPE": "G",
                "COMMODITY_TYPE": "En",
                "MARGINAL_PRICE": "-1",
            },
            {
                "RUN_TIME": "12/10/2026",
                "MKT_TYPE": "RTD",
                "TIME_INTERVAL": "12/10/2026 12:10:00 AM",
                "REGION_NAME": "CLUZ",
                "RESOURCE_NAME": "01SOLAR_G01",
                "RESOURCE_TYPE": "G",
                "COMMODITY_TYPE": "En",
                "MARGINAL_PRICE": "-250.50",
            },
            {
                "RUN_TIME": "EOF",
                "MKT_TYPE": "",
                "TIME_INTERVAL": "",
                "REGION_NAME": "",
                "RESOURCE_NAME": "",
                "RESOURCE_TYPE": "",
                "COMMODITY_TYPE": "",
                "MARGINAL_PRICE": "not_a_number",
            },
            {
                "RUN_TIME": "12/10/2026",
                "MKT_TYPE": "RTD",
                "TIME_INTERVAL": "12/10/2026 12:15:00 AM",
                "REGION_NAME": "CLUZ",
                "RESOURCE_NAME": "03PAGBIL_G03",
                "RESOURCE_TYPE": "G",
                "COMMODITY_TYPE": "En",
                "MARGINAL_PRICE": "",
            },
        ]
    )


def test_row_accounting_shape_invariant():
    """Shape invariant: kept rows + dropped rows must equal input row count."""
    raw = make_fixture()
    df = add_time_features(flag_sentinel(coerce_types(raw)))
    kept, n_dropped = drop_unusable(df, ["MARGINAL_PRICE", "TIME_INTERVAL"])
    assert len(kept) + n_dropped == len(raw)
    assert len(kept) == 2
    assert n_dropped == 3


def test_sentinel_is_excluded_domain_rule():
    """Domain rule: -1 sentinel prices must become NaN and never enter averages."""
    raw = make_fixture()
    df = flag_sentinel(coerce_types(raw))
    assert df["price_was_sentinel"].sum() == 1
    assert pd.isna(df.loc[df["price_was_sentinel"], "MARGINAL_PRICE"]).all()


def test_negative_wesm_prices_survive_cleaning():
    """Bug regression test: valid negative WESM offers (e.g. -250.50) are retained."""
    raw = make_fixture()
    df = add_time_features(flag_sentinel(coerce_types(raw)))
    kept, _ = drop_unusable(df, ["MARGINAL_PRICE", "TIME_INTERVAL"])
    assert (kept["MARGINAL_PRICE"] == -250.50).sum() == 1
