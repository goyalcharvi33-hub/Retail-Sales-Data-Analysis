
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load cleaned data
df = pd.read_csv("cleaned_sales_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

import os
os.makedirs("charts", exist_ok=True)

# Set chart style
plt.style.use("ggplot")

# =============================
# CHART 1: MONTHLY REVENUE
# =============================

df["Month"] = df["Date"].dt.month

monthly_sales = df.groupby("Month")["Revenue"].sum()

plt.figure(figsize=(10, 5))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o", linewidth=2)

plt.title("Monthly Revenue Trend", fontsize=15)
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.xticks(range(1, 13))
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("charts/monthly_revenue.png", dpi=300)
plt.show()

# =============================
# CHART 2: PRODUCT REVENUE
# =============================

product_sales = df.groupby("Product")["Revenue"].sum().sort_values()

plt.figure(figsize=(10, 6))
plt.barh(product_sales.index, product_sales.values)

plt.title("Revenue by Product", fontsize=15)
plt.xlabel("Revenue (Rs.)")
plt.ylabel("Product")

plt.tight_layout()
plt.savefig("charts/product_revenue.png", dpi=300)
plt.show()

# =============================
# CHART 3: CITY REVENUE
# =============================

city_sales = df.groupby("City")["Revenue"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
plt.bar(city_sales.index, city_sales.values)

plt.title("City-wise Revenue", fontsize=15)
plt.xlabel("City")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=30)

plt.tight_layout()
plt.savefig("charts/city_revenue.png", dpi=300)
plt.show()

# =============================
# CHART 4: CATEGORY REVENUE
# =============================

category_sales = df.groupby("Category")["Revenue"].sum()

plt.figure(figsize=(8, 8))
plt.pie(
    category_sales.values,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Revenue Contribution by Category", fontsize=15)

plt.tight_layout()
plt.savefig("charts/category_revenue.png", dpi=300)
plt.show()

print("All charts created successfully!")
print("Charts are saved inside the charts folder.")
