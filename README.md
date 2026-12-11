# WESM Real-Time Marginal Prices: Regional Price Separation Across Luzon, Visayas, and Mindanao

## What It Is
This project investigates how 5-minute Real-Time Dispatch (RTD) marginal resource prices differ across the three Philippine grid regions—Luzon (`CLUZ`), Visayas (`CVIS`), and Mindanao (`CMIN`)—and measures how frequently transmission constraints create regional price separation. It uses 5-minute WESM RTD Marginal Price (`MP`) interval logs published by the Independent Electricity Market Operator of the Philippines (IEMOP).

## How to Run It
From a fresh clone of this repository:

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# 2. Install pinned dependencies
pip install -r requirements.txt

# 3. Run the automated test suite (no raw data required)
python -m pytest -q

# 4. Place raw IEMOP CSV file(s) inside data/raw/, then run the pipeline
python -m src.pipeline
