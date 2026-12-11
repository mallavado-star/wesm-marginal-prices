from pathlib import Path
from src.load import load_raw
from src.clean import coerce_types, flag_sentinel, add_time_features, drop_unusable
from src.analyse import (
    summarize_by_region,
    hourly_by_region,
    interval_price_gaps,
    top_marginal_resources,
)
from src.visualise import save_charts

RAW_PATH = Path("data/raw/MP_20261210.csv")
PROCESSED_DIR = Path("data/processed")


def main() -> None:
    """Run the full WESM RTD marginal price pipeline end to end."""
    raw = load_raw(RAW_PATH)

    df = coerce_types(raw)
    n_unparseable = int(df["MARGINAL_PRICE"].isna().sum())
    df = flag_sentinel(df)
    n_sentinel = int(df["price_was_sentinel"].sum())
    df = add_time_features(df)
    df, n_dropped = drop_unusable(df, ["MARGINAL_PRICE", "TIME_INTERVAL"])

    print(
        f"Loaded {len(raw):,} | unparseable prices: {n_unparseable:,} | "
        f"-1 placeholders: {n_sentinel:,} | dropped: {n_dropped:,} | kept: {len(df):,}"
    )
    assert len(df) + n_dropped == len(raw), "Row accounting invariant failed"

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_DIR / "cleaned_rtd.csv", index=False)

    region_summary = summarize_by_region(df)
    hourly = hourly_by_region(df)
    per_interval, gap = interval_price_gaps(df)
    top_res = top_marginal_resources(df)

    print("\n--- Regional Summary (PHP/MWh) ---")
    print(region_summary)
    print(
        f"\nIntervals with 2+ regions: {len(gap):,} | "
        f"Intervals with a price gap: {(gap > 0).sum():,} ({(gap > 0).mean():.1%})"
    )
    print("\n--- Top Marginal Resources ---")
    print(top_res)

    save_charts(region_summary, hourly, per_interval, df, out_dir=PROCESSED_DIR)

    hi, lo = region_summary.index[0], region_summary.index[-1]
    ratio = region_summary.loc[hi, "mean"] / region_summary.loc[lo, "mean"]
    peak_hour = int(hourly.mean(axis=1).idxmax())

    print(
        f"\nFINDING: In this file ({df['TIME_INTERVAL'].min():%b %d} to {df['TIME_INTERVAL'].max():%b %d, %Y}), "
        f"{hi} had the highest mean RTD marginal price at {region_summary.loc[hi, 'mean']:,.0f} PHP/MWh, "
        f"{ratio:.2f}x that of {lo} ({region_summary.loc[lo, 'mean']:,.0f}). "
        f"Prices peaked around hour {peak_hour}:00. "
        f"Limitation: the file lists only price-setting units, not a price for every region in every interval."
    )


if __name__ == "__main__":
    main()
