from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


def save_charts(
    region_summary: pd.DataFrame,
    hourly: pd.DataFrame,
    per_interval: pd.DataFrame,
    df: pd.DataFrame,
    out_dir: str | Path = "data/processed",
) -> None:
    """Generate and save the three analytical charts with honest baselines."""
    output_path = Path(out_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Chart 1: Mean price by region (bars start at zero)
    ax = region_summary["mean"].plot.bar(figsize=(5, 4), rot=0, color="#2a6f97")
    ax.set_title("Mean RTD marginal price by region")
    ax.set_xlabel("Region")
    ax.set_ylabel("PHP/MWh")
    plt.tight_layout()
    plt.savefig(output_path / "region_means.png", dpi=150, bbox_inches="tight")
    plt.close()

    # Chart 2: Mean price by hour of day
    ax = hourly.plot(marker="o", figsize=(9, 4.5))
    ax.set_title("Average RTD marginal price by hour and region")
    ax.set_xlabel("Hour of day (interval end)")
    ax.set_ylabel("Marginal price (PHP/MWh)")
    ax.grid(alpha=0.3)
    ax.legend(title="Region")
    plt.tight_layout()
    plt.savefig(output_path / "hourly_by_region.png", dpi=150, bbox_inches="tight")
    plt.close()

    # Chart 3: 5-minute price series per region
    ts = (
        per_interval
        if len(per_interval)
        else df.pivot_table(
            index="TIME_INTERVAL", columns="REGION_NAME", values="MARGINAL_PRICE"
        )
    )
    ax = ts.plot(figsize=(10, 4), alpha=0.8)
    ax.set_title("5-minute marginal price by region")
    ax.set_xlabel("Interval")
    ax.set_ylabel("PHP/MWh")
    plt.tight_layout()
    plt.savefig(output_path / "timeseries.png", dpi=150, bbox_inches="tight")
    plt.close()
