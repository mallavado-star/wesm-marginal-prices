import pandas as pd


def summarize_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Compute count, mean, median, min, and max marginal price per region."""
    return (
        df.groupby("REGION_NAME")["MARGINAL_PRICE"]
        .agg(n="count", mean="mean", median="median", min="min", max="max")
        .round(2)
        .sort_values("mean", ascending=False)
    )


def hourly_by_region(df: pd.DataFrame) -> pd.DataFrame:
    """Compute mean marginal price by hour of day and region."""
    return df.pivot_table(
        index="hour",
        columns="REGION_NAME",
        values="MARGINAL_PRICE",
        aggfunc="mean",
    )


def interval_price_gaps(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Compute regional price spread (max - min) per 5-minute interval.

    Only evaluates intervals where at least two regions have marginal units.
    """
    per_interval = (
        df.groupby(["TIME_INTERVAL", "REGION_NAME"])["MARGINAL_PRICE"]
        .mean()
        .unstack()
        .dropna(thresh=2)
    )
    gap = (per_interval.max(axis=1) - per_interval.min(axis=1)).rename("gap")
    return per_interval, gap


def top_marginal_resources(df: pd.DataFrame, n: int = 10) -> pd.Series:
    """Return the top `n` resources that set the marginal price most often."""
    return df["RESOURCE_NAME"].value_counts().head(n)
