
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("cleaned_sales_data.csv")

# Convert date column
df["Date"] = pd.to_datetime(df["Date"])

# -----------------------------
# BUSINESS KPIs
# -----------------------------

total_revenue = df["Revenue"].sum()
total_orders = df["Sale_ID"].nunique()
total_units_sold = df["Quantity"].sum()
average_order_value = total_revenue / total_orders

print("=" * 45)
print("           SALES PERFORMANCE REPORT")
print("=" * 45)

print(f"Total Revenue       : Rs. {total_revenue:,.2f}")
print(f"Total Orders       : {total_orders:,}")
print(f"Total Units Sold   : {total_units_sold:,}")
print(f"Average Order Value: Rs. {average_order_value:,.2f}")

# -----------------------------
# PRODUCT ANALYSIS
# -----------------------------

product_analysis = df.groupby("Product").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum"),
    Total_Orders=("Sale_ID", "count")
).sort_values("Total_Revenue", ascending=False)

print("\nPRODUCT PERFORMANCE")
print(product_analysis)

best_product = product_analysis["Total_Revenue"].idxmax()

print("\nBest Performing Product:", best_product)

# -----------------------------
# CATEGORY ANALYSIS
# -----------------------------

category_analysis = df.groupby("Category").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Quantity=("Quantity", "sum")
).sort_values("Total_Revenue", ascending=False)

print("\nCATEGORY PERFORMANCE")
print(category_analysis)

# -----------------------------
# CITY ANALYSIS
# -----------------------------

city_analysis = df.groupby("City").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Orders=("Sale_ID", "count"),
    Total_Quantity=("Quantity", "sum")
).sort_values("Total_Revenue", ascending=False)

print("\nCITY PERFORMANCE")
print(city_analysis)

best_city = city_analysis["Total_Revenue"].idxmax()

print("\nTop Performing City:", best_city)

# -----------------------------
# PAYMENT ANALYSIS
# -----------------------------

payment_analysis = df.groupby("Payment_Method").agg(
    Total_Orders=("Sale_ID", "count"),
    Total_Revenue=("Revenue", "sum")
).sort_values("Total_Revenue", ascending=False)

print("\nPAYMENT METHOD ANALYSIS")
print(payment_analysis)

# -----------------------------
# MONTHLY ANALYSIS
# -----------------------------

df["Month"] = df["Date"].dt.month

monthly_analysis = df.groupby("Month").agg(
    Total_Revenue=("Revenue", "sum"),
    Total_Orders=("Sale_ID", "count")
).sort_index()

print("\nMONTHLY SALES PERFORMANCE")
print(monthly_analysis)

best_month = monthly_analysis["Total_Revenue"].idxmax()

print("\nBest Sales Month:", best_month)

# -----------------------------
# NUMPY ANALYSIS
# -----------------------------

revenues = df["Revenue"].to_numpy()

print("\nNUMPY REVENUE ANALYSIS")
print("Maximum Revenue:", np.max(revenues))
print("Minimum Revenue:", np.min(revenues))
print("Mean Revenue:", np.mean(revenues))
print("Median Revenue:", np.median(revenues))
print("Revenue Standard Deviation:", np.std(revenues))

# -----------------------------
# SAVE REPORTS
# -----------------------------

product_analysis.to_csv("product_analysis.csv")
category_analysis.to_csv("category_analysis.csv")
city_analysis.to_csv("city_analysis.csv")
payment_analysis.to_csv("payment_analysis.csv")
monthly_analysis.to_csv("monthly_analysis.csv")

print("\n" + "=" * 45)
print("ANALYSIS COMPLETED SUCCESSFULLY!")
print("Reports have been saved.")
print("=" * 45)
