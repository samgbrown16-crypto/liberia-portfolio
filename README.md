# Liberia Maritime Trade & Public Health Analysis

A data science portfolio project analyzing Liberia's daily port activity (2019–2026) alongside World Health Organization (WHO) public health and nutrition indicators.

## Key Findings
- **Port Specialization:** Monrovia serves as Liberia's primary import hub (15.9M metric tons across 2,091 port calls), while Buchanan dominates exports (39.7M metric tons across 1,176 port calls).
- **Shipping Growth:** Annual port calls grew from 341 in 2019 to 561 in 2026, with a brief dip in 2021 followed by steady expansion from 2022 onward.
- **2027 Forecast:** A simple linear trend projects 557.6 port calls in 2027 (+33.15 calls/year average growth from 2019–2026).
- **Public Health Trends:** Combines WHO GHO time series for nutrition (1980–2024), tuberculosis incidence and treatment coverage (2000–2025), and broader health statistics (1954–2025).

## Project Structure
liberia-portfolio/
├── data/raw/                         # Source CSV files (Port activity + WHO GHO)
├── scripts/
│   ├── run_eda.py                    # Data audit & annual port calls chart
│   ├── 02_port_trends_and_health.py  # Port split & TB trend visuals
│   └── 03_forecast_2027.py           # Linear-trend 2027 port calls forecast
└── outputs/                          # Generated charts and summary CSVs

## How to Run Locally
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install pandas matplotlib
python .\scripts\run_eda.py
python .\scripts\02_port_trends_and_health.py
python .\scripts\03_forecast_2027.py
