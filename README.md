# Market Clearing Prices in the WESM: How Real-Time Marginal Offers Differ Across Luzon, Visayas, and Mindanao
*Tracking market prices across the three Philippine grids to see where electricity costs more (Oct 26 – Nov 25, 2026)*

## Project Overview
This project investigates how 5-minute Real-Time Dispatch (`RTD`) marginal resource prices differ across the three Philippine grid regions—Luzon (`CLUZ`), Visayas (`CVIS`), and Mindanao (`CMIN`)—to identify where electricity costs more during the November 2026 WESM billing period (`Oct 26 – Nov 25, 2026`). It analyzes 5-minute WESM RTD Marginal Price (`MP`) interval logs published by the Independent Electricity Market Operator of the Philippines (IEMOP), comparing overall regional price levels, hourly pricing profiles, and the generating units that set marginal prices most frequently.

## Data Scope & Methodology
* **Source:** IEMOP 5-minute Real-Time Dispatch (`RTD`) Marginal Price (`MP`) logs (`MP_20261026.csv` through `MP_20261125.csv`, 31 daily files).
* **Data Cleaning:**
  * Combines all 31 daily CSV files (`27,533` raw rows) and validates required schema columns (`RUN_TIME`, `MKT_TYPE`, `TIME_INTERVAL`, `REGION_NAME`, `RESOURCE_NAME`, `RESOURCE_TYPE`, `COMMODITY_TYPE`, `MARGINAL_PRICE`).
  * Flags and removes `233` non-clearing `-1` sentinel placeholder records, retaining `27,300` valid price-setting intervals—including valid negative offers down to the WESM price floor (`-10,000 PHP/MWh`).
* **Scope Note:** IEMOP `MP` logs capture only the marginal price-setting generating units recorded per 5-minute dispatch interval rather than simultaneous nodal locational marginal prices (LMPs) across all three grids. Regional metrics therefore reflect observed marginal offer levels per region when setting the price.

## Key Findings (Oct 26 – Nov 25, 2026)
* **Regional Price Comparison:** Visayas (`CVIS`) recorded the highest mean RTD marginal offer price at **19,182 PHP/MWh**—**2.89×** higher than Luzon (`CLUZ`) at **6,639 PHP/MWh**.
* **Hourly Pricing Profile:** Average regional marginal prices peaked around hour **18:00** (evening peak demand window).

## Repository Structure
```text
wesm-marginal-prices/
├── data/
│   └── raw/                  # Daily IEMOP RTD Marginal Price CSVs (Oct 26 – Nov 25, 2026)
├── notebooks/
│   └── 01-WESM_clearing_price.ipynb      # Google Colab / Jupyter exploratory analysis & visualizations
├── src/                      # Modular data loading, cleaning, and pipeline scripts
├── tests/                    # Automated unit tests (pytest)
├── requirements.txt          # Python dependencies
└── README.md

## How to Run

### Option 1: Google Colab
1. Click the **Open in Colab** badge above or open [`notebooks/01-WESM_clearing_price.ipynb`](https://colab.research.google.com/github/mallavado-star/wesm-marginal-prices/blob/main/notebooks/01-WESM_clearing_price.ipynb).
2. Run all cells and upload the 31 daily IEMOP `MP_*.csv` files when prompted in Step 1.

### Option 2: Local / GitHub Codespaces
```bash
# Install pinned dependencies
python -m pip install --only-binary=:all: -r requirements.txt

# Run unit tests
python -m pytest -v

# Execute the analysis pipeline
python -m src.pipeline
