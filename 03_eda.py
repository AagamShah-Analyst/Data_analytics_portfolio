import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 

df = pd.read_csv("sales_trend_analysis.csv")

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

print("Dataset loaded successfully")
print(df.shape)

df["Year"] = df["Order_Date"].dt.year
df["Month"] = df["Order_Date"].dt.month
df["Month_Name"] = df["Order_Date"].dt.month_name()
df["Quarter"] = df["Order_Date"].dt.quarter

print("Date Columns Created")
print(df[["Order_Date","Year","Month","Month_Name","Quarter"]].head())

# Business KPI Analysis

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order_ID"].nunique()
total_customers = df["Customer_ID"].nunique()
total_quantity = df["Quantity"].sum()

average_order_value =total_sales/total_orders
profit_margin = (total_profit/total_sales)*100

print("====== BUSINESS KPIs ======")

print(f"Total Sales :  ₹{total_sales:,.2f}")
print(f"Total Profit :  ₹{total_profit:,.2f}")
print(f"Total Orders : {total_orders:,}")
print(f"Total Customers : {total_customers:,}")
print(f"Total Quantity Sold : {total_quantity:,}")
print(f"Total Average Value : ₹{average_order_value:,.2f}")
print(f"Profit Margin : {profit_margin:2f}%")

# Category Performance Analysis

category_analysis = (df.groupby("Category").agg(Total_Sales = ("Sales","sum"),Total_profit =("Profit","sum"),Quantity_sold = ("Quantity","sum"),Orders = ("Order_ID","nunique" )).sort_values("Total_Sales",ascending= False))

print("========Category Performance========")
print(category_analysis)

# Sales by Category

plt.figure(figsize=(10,6))

sns.barplot(data = category_analysis.reset_index(),x="Category",y="Total_Sales")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total_Sales")
plt.xticks(rotation=30)

plt.tight_layout()
plt.show()

 # Monthly trend Analysis

monthly_sales = (df.groupby(["Year","Month"]).agg(Total_Sales = ("Sales","sum"),total_profit =("Profit","sum"),Orders = ("Order_ID","nunique")).reset_index())

 # Create a proper date for Plotting
monthly_sales["Date"] = pd.to_datetime(monthly_sales["Year"].astype(str)+ "-" + monthly_sales["Month"].astype(str)+ "-01")
# pd.to_datetime(monthly_sales["Date"])+
monthly_sales =monthly_sales.sort_values("Date")

print("======Monthly Sales Trend======")
print(monthly_sales.head(12))  

# Monthly Sales Trend Chart     

plt.figure(figsize=(14,6))

plt.plot(monthly_sales["Date"],monthly_sales["Total_Sales"],marker = "o")

plt.title("Monthly Sales Trend")
plt.xlabel("Date")
plt.ylabel("Total_Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

