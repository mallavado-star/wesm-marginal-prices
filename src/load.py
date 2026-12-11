from pathlib import Path
import pandas as pd

EXPECTED_COLUMNS = [
    "RUN_TIME",
    "MKT_TYPE",
    "TIME_INTERVAL",
    "REGION_NAME",
    "RESOURCE_NAME",
    "RESOURCE_TYPE",
    "COMMODITY_TYPE",
    "MARGINAL_PRICE",
]


def load_raw(path: str | Path) -> pd.DataFrame:
    """Load one raw WESM RTD CSV or combine all CSVs in a directory as strings."""
    filepath = Path(path)
    files = sorted(filepath.glob("*.csv")) if filepath.is_dir() else ([filepath] if filepath.exists() else [])
    if not files:
        raise SystemExit(f"Missing CSV files in {filepath}: see README.md for data placement.")

    frames = []
    for f in files:
        df = pd.read_csv(f, dtype=str)
        df.columns = df.columns.str.strip()
        missing = set(EXPECTED_COLUMNS) - set(df.columns)
        assert not missing, f"Schema changed in {f.name}: missing columns {missing}"
        frames.append(df)

    raw = pd.concat(frames, ignore_index=True)
    assert len(raw) > 0, "Loaded empty data"
    return raw
