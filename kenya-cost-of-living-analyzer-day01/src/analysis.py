import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
OUT = ROOT / "visualizations"
OUT.mkdir(exist_ok=True)

food = pd.read_csv(DATA / "food_prices_clean.csv", parse_dates=["period_date"])
fuel = pd.read_csv(ROOT / "data" / "raw" / "fuel_prices_major_towns.csv")

# 1. Latest Nairobi food prices
latest_date = food["period_date"].max()
latest = food[food["period_date"] == latest_date].copy()
latest = latest.sort_values("value")

plt.figure(figsize=(10, 6))
plt.barh(latest["product"], latest["value"])
plt.xlabel("Price (KES)")
plt.ylabel("Product")
plt.title(f"Nairobi staple food prices — {latest_date:%B %Y}")
plt.tight_layout()
plt.savefig(OUT / "01_latest_nairobi_food_prices.png", dpi=180)
plt.close()

# 2. Food price trends
plt.figure(figsize=(12, 6))
for product, group in food.groupby("product"):
    plt.plot(group["period_date"], group["value"], label=product)
plt.title("Nairobi staple food price trends")
plt.xlabel("Date")
plt.ylabel("Price (KES)")
plt.legend()
plt.tight_layout()
plt.savefig(OUT / "02_nairobi_food_price_trends.png", dpi=180)
plt.close()

# 3. Fuel comparison by town
pivot = fuel.pivot(index="Town", columns="Product", values="Price_KES_Per_Litre")
ax = pivot.plot(kind="bar", figsize=(11, 6))
ax.set_title("Fuel prices across selected Kenyan towns")
ax.set_xlabel("Town")
ax.set_ylabel("KES per litre")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(OUT / "03_fuel_prices_by_town.png", dpi=180)
plt.close()

# 4. Fuel price range
summary = fuel.groupby("Product")["Price_KES_Per_Litre"].agg(["min","max","mean"])
summary["range"] = summary["max"] - summary["min"]
summary.to_csv(DATA / "fuel_price_summary.csv")

print("Latest food date:", latest_date.date())
print("\\nLatest Nairobi food prices:")
print(latest[["product","value","unit"]].to_string(index=False))
print("\\nFuel summary:")
print(summary.round(2))
