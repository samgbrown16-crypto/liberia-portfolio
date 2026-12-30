from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"
OUT_DIR = BASE_DIR / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Monrovia vs Buchanan Annual Trade (Imports & Exports)
port = pd.read_csv(DATA_DIR / "liberia-daily-port-activity-data-and-shipment-estimates.csv")
annual_port = port.groupby(["year", "portname"], as_index=False)[["import", "export", "portcalls"]].sum()

fig, axes = plt.subplots(1, 2, figsize=(12, 4.8), sharex=True)
for portname, color in [("Monrovia", "#1f77b4"), ("Buchanan", "#ff7f0e")]:
    sub = annual_port[annual_port["portname"] == portname]
    axes[0].plot(sub["year"], sub["import"] / 1e6, marker="o", label=portname, color=color)
    axes[1].plot(sub["year"], sub["export"] / 1e6, marker="o", label=portname, color=color)

axes[0].set_title("Annual Imports (Millions of Metric Tons)")
axes[1].set_title("Annual Exports (Millions of Metric Tons)")
for ax in axes:
    ax.set_xlabel("Year")
    ax.grid(True, alpha=0.3)
    ax.legend()

plt.suptitle("Liberia Maritime Trade: Monrovia vs. Buchanan (2019-2026)", fontsize=13)
plt.tight_layout()
plt.savefig(OUT_DIR / "port_trade_comparison.png", dpi=150)
plt.close()

# 2. Tuberculosis Incidence vs Treatment Coverage (2000-2025)
tb = pd.read_csv(DATA_DIR / "tuberculosis_indicators_lbr.csv", low_memory=False)
tb_sub = tb[tb["GHO (CODE)"].isin(["MDG_0000000020", "TB_1"])].copy()
tb_pivot = tb_sub.pivot_table(index="STARTYEAR", columns="GHO (CODE)", values="Numeric", aggfunc="mean").sort_index()

fig, ax1 = plt.subplots(figsize=(9, 4.8))
ax1.plot(tb_pivot.index, tb_pivot["MDG_0000000020"], color="#d62728", marker="o", label="Incidence (per 100k)")
ax1.set_xlabel("Year")
ax1.set_ylabel("Incidence per 100,000 population", color="#d62728")
ax1.tick_params(axis="y", labelcolor="#d62728")
ax1.grid(True, alpha=0.3)

ax2 = ax1.twinx()
ax2.plot(tb_pivot.index, tb_pivot["TB_1"], color="#2ca02c", marker="s", linestyle="--", label="Treatment Coverage (%)")
ax2.set_ylabel("Treatment Coverage (%)", color="#2ca02c")
ax2.tick_params(axis="y", labelcolor="#2ca02c")

plt.title("Liberia Tuberculosis Incidence vs. Treatment Coverage (2000-2025)")
fig.tight_layout()
plt.savefig(OUT_DIR / "tb_trends_liberia.png", dpi=150)
plt.close()

# Save clean CSV summaries for GitHub / dashboard use
annual_port.to_csv(OUT_DIR / "annual_port_summary.csv", index=False)
tb_pivot.to_csv(OUT_DIR / "tb_summary_2000_2025.csv")
print("Saved charts and CSV summaries to:", OUT_DIR)
