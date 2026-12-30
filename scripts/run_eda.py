from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"
OUT_DIR = BASE_DIR / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

port_files = list(DATA_DIR.glob("*port-activity*"))
if not port_files:
    raise FileNotFoundError("Port activity file not found in data/raw")

port = pd.read_csv(port_files[0])
port["date"] = pd.to_datetime(port["date"], utc=True).dt.tz_localize(None)

port_summary = port.groupby("portname", as_index=False)[["portcalls", "import", "export"]].sum()
print("\nPort totals:")
print(port_summary.to_string(index=False))

annual_calls = port.groupby("year", as_index=False)["portcalls"].sum()
plt.figure(figsize=(8, 4.5))
plt.plot(annual_calls["year"], annual_calls["portcalls"], marker="o")
plt.title("Liberia Annual Port Calls (2019-2026)")
plt.xlabel("Year")
plt.ylabel("Port Calls")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(OUT_DIR / "annual_port_calls.png", dpi=150)
plt.close()

for pattern in ["*nutrition_indicators_lbr*", "*tuberculosis_indicators_lbr*", "*world_health_statistics_indicators_lbr*"]:
    matches = list(DATA_DIR.glob(pattern))
    if matches:
        df = pd.read_csv(matches[0], low_memory=False)
        print(f"{matches[0].name}: {len(df)} rows | years {df['STARTYEAR'].min()}-{df['ENDYEAR'].max()}")
