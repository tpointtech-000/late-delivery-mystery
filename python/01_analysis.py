from pathlib import Path
import numpy as np
import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)
csv_path = Path(__file__).resolve().parent.parent / "data" / "clean" / "orders_clean.csv"
df = pd.read_csv(csv_path)


def late_summary(column):
    out = df.groupby(column)["late_flag"].agg(
        total_orders = "count", late_orders = "sum", late_pct = "mean"
    )
    out["late_pct"] = (out["late_pct"]*100).round(2)
    return out

df["rush_hour"] = np.where(df["order_hour"].isin([13, 14, 20, 21, 22]), "Rush", "Normal")
known = df[df["weather"] != "Unknown"]
combo = known.pivot_table(index="weather", columns="rush_hour", values="late_flag", aggfunc="mean") * 100
print(combo.round(2))