import pandas as pd

df = pd.read_csv("sales_dataset.csv")
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

print("FIRST FIVE ROWS")
print(df.head())
print("\nDATASET SHAPE:", df.shape)
print("\nDATA TYPES")
print(df.dtypes)
print("\nMISSING VALUES")
print(df.isna().sum())
print("\nDUPLICATE ROWS:", df.duplicated().sum())
print("\nNUMERICAL SUMMARY")
print(df[["Quantity", "Sales", "Cost", "Profit"]].describe().round(2))

print("\nSALES BY CATEGORY")
print(df.groupby("Category")["Sales"].sum().sort_values(ascending=False).round(2))
print("\nPROFIT BY REGION")
print(df.groupby("Region")["Profit"].sum().sort_values(ascending=False).round(2))
print("\nTOP 10 PRODUCTS BY SALES")
print(df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(10).round(2))

df.to_csv("Task2_EDA/cleaned_sales_dataset.csv", index=False)
print("\nSaved cleaned dataset to Task2_EDA/cleaned_sales_dataset.csv")
