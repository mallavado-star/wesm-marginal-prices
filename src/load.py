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
    """Load raw WESM RTD CSV as strings and verify the expected schema.

    Reading all columns as text prevents silent type-coercion bugs before
    the cleaning module runs. Fails fast if the file is missing, empty,
    or missing required columns.
    """
    filepath = Path(path)
    try:
        raw = pd.read_csv(filepath, dtype=str)
    except FileNotFoundError:
        raise SystemExit(f"Missing {filepath}: see README.md for data placement.")

    raw.columns = raw.columns.str.strip()
    missing = set(EXPECTED_COLUMNS) - set(raw.columns)
    assert not missing, f"Schema changed: missing columns {missing}"
    assert len(raw) > 0, "Loaded an empty file"
    return raw
