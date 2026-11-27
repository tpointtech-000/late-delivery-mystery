from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

root = Path(__file__).resolve().parent.parent
df = pd.read_csv(root / "data" / "clean" / "orders_clean.csv")
charts = root / "charts"
charts.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")
RUSH_HOURS = [13, 14, 20, 21, 22]
df["rush_hour"] = np.where(df["order_hour"].isin(RUSH_HOURS), "Rush", "Normal")
overall = df["late_flag"].mean() * 100

by_hour = df.groupby("order_hour")["late_flag"].mean() * 100
colors = ["#d9534f" if h in RUSH_HOURS else "#9aa5b1" for h in by_hour.index]

plt.figure(figsize=(10, 5))
plt.bar(by_hour.index, by_hour.values, color=colors)
plt.axhline(overall, color="black", linestyle="--", linewidth=1)
plt.text(10, overall + 1.5, f"overall: {overall}:.1f%")
plt.title("Late deliveries spike at Lunch and Dinner Time")
plt.xlabel("Order hour (24-hour clock)")
plt.ylabel("% of orders late")
plt.xticks(by_hour.index)
plt.tight_layout()
plt.savefig(charts / "01_late_by_hour.png", dpi=200)
plt.show()

by_area = (df.groupby("area")["late_flag"].mean() * 100).round(1)
by_area = by_area.sort_values(ascending=False).reset_index(name="late_pct")

plt.figure(figsize=(9, 5))
ax = sns.barplot(data=by_area, x="late_pct", y="area", color="#4c78a8")
ax.bar_label(ax.containers[0], fmt="%.1f%%", padding=3)
plt.title("Gaur City and Sector 62 have the most late orders")
plt.xlabel("% of orders late")
plt.ylabel("")
plt.xlim(0, 60)
plt.tight_layout()
plt.savefig(charts / "02_late_by_area.png", dpi=150)
plt.show()


known = df[df["weather"] != "Unknown"]
combo = known.pivot_table(index="weather", columns="rush_hour",
                          values="late_flag", aggfunc="mean") * 100
combo = combo.loc[["Clear", "Fog", "Rain"], ["Normal", "Rush"]]

plt.figure(figsize=(6, 4.5))
sns.heatmap(combo, annot=True, fmt=".1f", cmap="Reds", cbar_kws={"label": "% late"})
plt.title("Rush hour hurts more than weather")
plt.xlabel("")
plt.ylabel("")
plt.tight_layout()
plt.savefig(charts / "03_weather_vs_rush.png", dpi=150)
plt.show()



dist = df.dropna(subset=["distance_km"])

plt.figure(figsize=(9, 5))
sns.regplot(data=dist, x="distance_km", y="delay_min",
            scatter_kws={"alpha": 0.25, "s": 15}, line_kws={"color": "red"})
plt.title("Distance barely changes how late an order is")
plt.xlabel("Distance (km)")
plt.ylabel("Delay (minutes)")
plt.tight_layout()
plt.savefig(charts / "04_distance_vs_delay.png", dpi=150)
plt.show()



# avg = df.groupby("rush_hour")[["promised_time_min", "delivery_time_min"]].mean().round(1)
# avg.columns = ["Promised", "Actual"]
#
# ax = avg.plot(kind="bar", figsize=(7, 5), color=["#9aa5b1", "#d9534f"])
# for container in ax.containers:
#     ax.bar_label(container, fmt="%.1f", padding=3)
# plt.title("The app promises the same time, even in rush hour")
# plt.xlabel("")
# plt.ylabel("Average minutes")
# plt.xticks(rotation=0)
# plt.ylim(0, 50)
# plt.tight_layout()
# plt.savefig(charts / "05_promised_vs_actual.png", dpi=150)
# plt.show()































