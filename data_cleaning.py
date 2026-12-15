import pandas  as pd
df = pd.read_csv("sales_trend_analysis.csv")

print("first 5 rows")
print(df.head())

print("Dataset Information")
print(df.info())

print("Dataset Shape")
print(df.shape)

print("Column Names")
print(df.columns.tolist())

print("missing values")
print(df.isnull().sum())

print("Duplicate rows")
print(df.duplicated().sum())

print("statistical Summary")
print(df.describe())

print("Data Types")
print(df.dtypes)

df["Order_Date"] = pd.to_datetime(df["Order_Date"])
print("Updated data types")
print(df.dtypes)

print("Invalid Quantity")
print(df[df["Quantity"]<=0])

print("Invalid Discount")
print(df[(df["Discount"] < 0) | (df["Discount"]>1)])

Calculate_sales = (df["Quantity"]*df["Unit_Price"]*(1-df["Discount"]))
Sales_difference  = abs(df["Sales"]- Calculate_sales)
print("Sales Calculation errors")
print((Sales_difference > 1).sum())

calculated_profit = df["Sales"]- df["Cost"]

profit_difference = abs(df["Profit"]-calculated_profit)
print("Profit Calculation Errors")
print((profit_difference > 1 ).sum())
