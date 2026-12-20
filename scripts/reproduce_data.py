"""Regenerate the derived companion data; source-listed tables remain unchanged."""
from concrete_dispatch_planner import compare_strategies
import csv
from pathlib import Path
rows=[]
for order in (2.75,4.75,5.5,8,12,18,24,31.5):
    for cap in (8,10):
        for threshold in (5,8):
            rows.append(compare_strategies(order,cap,threshold,150))
out=Path(__file__).resolve().parents[1]/"data"/"truck_split_scenarios.csv"
with out.open("w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(f"Wrote {len(rows)} scenarios to {out}")
