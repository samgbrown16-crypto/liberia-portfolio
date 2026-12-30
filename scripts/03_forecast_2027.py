from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"
OUT_DIR = BASE_DIR / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

port = pd.read_csv(DATA_DIR / "liberia-daily-port-activity-data-and-shipment-estimates.csv")
annual = port.groupby("year", as_index=False)[["portcalls", "import", "export"]].sum()

# Fit a simple linear trend on 2019-2026
x = annual["year"].values
y = annual["portcalls"].values
slope, intercept = np.polyfit(x, y, 1)

next_year = np.array([2027])
pred_2027 = slope * next_year[0] + intercept
trend_years = np.append(x, next_year)
trend_values = slope * trend_years + intercept

print(f"Annual trend slope: {slope:+.2f} port calls/year")
print(f"2026 actual port calls: {y[-1]:,}")
print(f"2027 linear-trend forecast: {pred_2027:.1f} port calls")

# Plot actuals + trend + 2027 forecast
plt.figure(figsize=(9, 4.8))
plt.plot(x, y, marker="o", color="#1f77b4", label="Actual (2019-2026)")
plt.plot(trend_years, trend_values, linestyle="--", color="#ff7f0e", label="Linear Trend")
plt.scatter([2027], [pred_2027], color="#d62728", s=80, zorder=5, label=f"2027 Forecast (~{pred_2027:.0f})")
plt.title("Liberia Annual Port Calls & 2027 Linear-Trend Forecast")
plt.xlabel("Year")
plt.ylabel("Port Calls")
plt.xticks(trend_years)
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(OUT_DIR / "port_calls_forecast_2027.png", dpi=150)
plt.close()

# Save forecast summary CSV
forecast_df = pd.DataFrame({
    "year": [2027],
    "forecast_portcalls": [round(float(pred_2027), 1)],
    "annual_slope": [round(float(slope), 2)],
})
forecast_df.to_csv(OUT_DIR / "port_calls_forecast_2027.csv", index=False)
print("Saved forecast chart and CSV to:", OUT_DIR)
