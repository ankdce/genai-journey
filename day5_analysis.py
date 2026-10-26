import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('orders.csv')
#print(df.head())
#print(df.info())
#print(df.describe())

#print("Rows and columns:", df.shape)
#print("Column names:", df.columns.tolist())
#print("Missing values per column:")
#print(df.isna().sum())
#print("Duplicate rows:", df.duplicated().sum())


#print(df["product"])

large_orders = df[df["quantity"] > 2]

#print(large_orders[["order_id", "product", "quantity"]].head())

df["revenue"] = df["quantity"] * df["unit_price"]
#print(df[["order_id", "product", "quantity", "revenue"]].head())

revenue_by_product = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
#print(revenue_by_product.head())
print("Total revenue by product:")
print(revenue_by_product)

revenue_by_Customer = df.groupby("customer")["revenue"].sum().sort_values(ascending=False)
print("Total revenue by customer:")
print(revenue_by_Customer)

#Average revenue per order
average_revenue_order = df["revenue"].mean()
print("Average revenue per order:", round(average_revenue_order, 2))

df["order_date"] = pd.to_datetime(df["order_date"],dayfirst=True)
df["month"] = df["order_date"].dt.to_period('M')
revenue_by_month = df.groupby("month")["revenue"].sum()
print("Total revenue by month:")
print(revenue_by_month)

revenue_by_product.plot(kind='bar', title='Total Revenue by Product')
plt.xlabel('Product')
plt.ylabel('Revenue')
plt.tight_layout()
plt.savefig('revenue_by_product.png')
plt.show()