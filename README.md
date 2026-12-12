# WESM Marginal Prices: Luzon vs. Visayas vs. Mindanao

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/mallavado-star/wesm-marginal-prices/blob/main/notebooks/01-WESM_clearing_price.ipynb)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)

> Where does electricity cost more in the Philippines? An analysis of 5-minute Real-Time Dispatch (RTD) marginal offer prices in the WESM across the three grids, for the billing period **Oct 26 – Nov 25, 2026**.

## Contents

- [Overview](#overview)
- [Key Findings](#key-findings)
- [Data](#data)
- [Methodology](#methodology)
- [Limitations](#limitations)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [Data Source & Attribution](#data-source--attribution)

## Overview

This project compares price levels across Luzon (`CLUZ`), Visayas (`CVIS`) and Mindanao (`CMIN`) in the Wholesale Electricity Spot Market (WESM). It uses the 5-minute RTD Marginal Price (`MP`) logs published by the Independent Electricity Market Operator of the Philippines (IEMOP).

It answers three questions:

1. How do overall price levels differ between regions?
2. What does the hourly price profile look like through the day?
3. Which generating units set the marginal price most often?

## Key Findings

| Metric | Result |
|---|---|
| Highest mean RTD marginal offer price | **Visayas (`CVIS`): 19,182 PHP/MWh** |
| Luzon (`CLUZ`) mean for comparison | 6,639 PHP/MWh |
| Visayas vs. Luzon | **2.89x higher** |
| Peak pricing hour (average across regions) | **18:00**, the evening demand peak |

<!-- Add the Mindanao (CMIN) mean and the most frequent price-setting units here. -->

> Figures are mean marginal *offer* prices of price-setting units, not nodal LMPs. See [Limitations](#limitations).

## Data

| Item | Detail |
|---|---|
| Source | IEMOP 5-minute RTD Marginal Price logs |
| Files | `MP_20261026.csv` to `MP_20261125.csv` (31 daily files) |
| Raw rows | 27,533 |
| Non-clearing placeholders removed | 233 (`MARGINAL_PRICE = -1`) |
| **Valid rows analysed** | **27,300** |



### Expected schema

| Column | Description |
|---|---|
| `RUN_TIME` | Timestamp of the dispatch run |
| `MKT_TYPE` | Market type (RTD) |
| `TIME_INTERVAL` | 5-minute interval being priced |
| `REGION_NAME` | Region: `CLUZ`, `CVIS` or `CMIN` |
| `RESOURCE_NAME` | Generating unit that set the marginal price |
| `RESOURCE_TYPE` | Type of resource |
| `COMMODITY_TYPE` | Commodity (energy / reserves) |
| `MARGINAL_PRICE` | Marginal offer price in PHP/MWh |

## Methodology

1. **Combine** all 31 daily CSVs into a single table.
2. **Validate** that all required schema columns are present.
3. **Remove** the 233 `-1` sentinel rows. These mark intervals with no clearing price, not real prices.
4. **Keep** valid negative offers. These are real prices down to the WESM price floor of **-10,000 PHP/MWh**.
5. **Aggregate** by region, hour of day, and price-setting unit, then visualise.

## Limitations

- **Not LMPs.** IEMOP `MP` logs record only the marginal (price-setting) unit per 5-minute interval, not simultaneous nodal locational marginal prices. Regional metrics show observed marginal offer levels, not what every node in a region paid.
- **Unweighted means.** Averages are over price-setting records. They are not weighted by time or by energy volume.
- **Single billing period.** Results cover one month and may not generalise across seasons.
- **Extreme prices.** Means can be pulled up by a few high-priced intervals. Check medians and percentiles in the notebook before drawing conclusions.

## Repository Structure

```text
wesm-marginal-prices/
├── data/
│   └── raw/                     # Daily IEMOP RTD CSVs (not tracked; download separately)
├── notebooks/
│   └── 01-WESM_clearing_price.ipynb   # Exploratory analysis and visualisations
├── src/                         # Data loading, cleaning and pipeline scripts
├── tests/                       # Unit tests (pytest)
├── requirements.txt             # Python dependencies
└── README.md
```

## Getting Started

### Option 1: Google Colab (no setup)

1. Click the **Open in Colab** badge at the top of this page.
2. Run all cells. When prompted in Step 1, upload the 31 daily `MP_*.csv` files.

### Option 2: Local or GitHub Codespaces

```bash
# 1. Install pinned dependencies
python -m pip install --only-binary=:all: -r requirements.txt

# 2. Put the 31 MP_*.csv files in data/raw/

# 3. Run the unit tests
python -m pytest -v

# 4. Run the analysis pipeline
python -m src.pipeline
```

## Data Source & Attribution

Market data is published by the [Independent Electricity Market Operator of the Philippines (IEMOP)](https://www.iemop.ph/). Check IEMOP's terms of use before redistributing the raw files.

