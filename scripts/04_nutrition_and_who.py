from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parent.parent
raw_dir = base_dir / "data" / "raw"
out_dir = base_dir / "outputs"
out_dir.mkdir(parents=True, exist_ok=True)

datasets = {
    "port_activity": "liberia-daily-port-activity-data-and-shipment-estimates.csv",
    "tb_indicators": "tuberculosis_indicators_lbr.csv",
    "nutrition_gho": "nutrition_indicators_lbr.csv",
    "who_general": "world_health_statistics_indicators_lbr.csv",
}

audit_rows = []
for name, filename in datasets.items():
    path = raw_dir / filename
    if not path.exists():
        continue
    df = pd.read_csv(path, low_memory=False)
    audit_rows.append({
        "dataset": name,
        "rows": len(df),
        "columns": len(df.columns),
        "missing_cells": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
    })

    if name == "nutrition_gho":
        summary = (
            df.groupby([c for c in ["Indicator", "GHO (CODE)"] if c in df.columns], dropna=False)
            .size()
            .reset_index(name="record_count")
            .sort_values("record_count", ascending=False)
        )
        summary.head(50).to_csv(out_dir / "nutrition_top_indicators.csv", index=False)

pd.DataFrame(audit_rows).to_csv(out_dir / "dataset_audit_summary.csv", index=False)
print("Saved outputs/dataset_audit_summary.csv")


