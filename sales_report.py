
import pandas as pd
from pathlib import Path

# Load cleaned data
df = pd.read_csv("cleaned_sales_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Calculate KPIs
total_revenue = df["Revenue"].sum()
total_orders = df["Sale_ID"].nunique()
total_units = df["Quantity"].sum()
average_order_value = total_revenue / total_orders

# Product analysis
product_sales = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
top_product = product_sales.index[0]

# City analysis
city_sales = df.groupby("City")["Revenue"].sum().sort_values(ascending=False)
top_city = city_sales.index[0]

# Category analysis
category_sales = df.groupby("Category")["Revenue"].sum().sort_values(ascending=False)
top_category = category_sales.index[0]

# Monthly analysis
monthly_sales = df.groupby(df["Date"].dt.month)["Revenue"].sum()
best_month_number = monthly_sales.idxmax()
best_month_name = pd.Timestamp(month=best_month_number, day=1, year=2025).strftime("%B")

# Build report
report = f"""
========================================
          RETAIL SALES REPORT
========================================

BUSINESS OVERVIEW

Total Revenue       : Rs. {total_revenue:,.2f}
Total Orders        : {total_orders:,}
Total Units Sold    : {total_units:,}
Average Order Value : Rs. {average_order_value:,.2f}

----------------------------------------
TOP BUSINESS PERFORMERS
----------------------------------------

Top Product       : {top_product}
Top City          : {top_city}
Top Category      : {top_category}
Best Sales Month  : {best_month_name}

----------------------------------------
PRODUCT REVENUE RANKING
----------------------------------------

{product_sales.to_string()}

----------------------------------------
CITY REVENUE RANKING
----------------------------------------

{city_sales.to_string()}

----------------------------------------
CATEGORY REVENUE RANKING
----------------------------------------

{category_sales.to_string()}

========================================
       END OF SALES REPORT
========================================
"""

# Create reports folder
Path("reports").mkdir(exist_ok=True)

# Save report
with open("reports/sales_report.txt", "w", encoding="utf-8") as file:
    file.write(report)

# Print report
print(report)

print("\nSales report saved successfully!")
