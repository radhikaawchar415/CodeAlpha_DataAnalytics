import os
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sales_dataset.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
out_dir = "Task3_Data_Visualization/charts"
os.makedirs(out_dir, exist_ok=True)

monthly_sales = df.groupby(df["Order_Date"].dt.to_period("M"))["Sales"].sum()
plt.figure(figsize=(10, 5))
monthly_sales.index = monthly_sales.index.astype(str)
monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(out_dir, "monthly_sales_trend.png"), dpi=150)
plt.close()

region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
plt.figure(figsize=(7, 5))
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig(os.path.join(out_dir, "sales_by_region.png"), dpi=150)
plt.close()

category_sales = df.groupby("Category")["Sales"].sum()
plt.figure(figsize=(7, 5))
category_sales.plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.title("Sales Share by Category")
plt.ylabel("")
plt.tight_layout()
plt.savefig(os.path.join(out_dir, "category_sales_share.png"), dpi=150)
plt.close()

print("Charts saved in", out_dir)
