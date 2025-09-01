import pandas as pd

# #Q.1 Load CSVs
orders = pd.read_csv("orders.csv", parse_dates=["order_date"])
customers = pd.read_csv("customers.csv")

# print(orders.head())
# print(customers.head())


# #Q.2. How many unique customers?
# print(orders["customer_id"].nunique())

# #Q.3. Which category has the most sales (amount)?
# print(orders.groupby("category")["amount"].sum().sort_values(ascending=False))

# #Q.4. Top 5 most popular products by quantity
# print(orders.groupby("product_name")["quantity"].sum().sort_values(ascending=False).head(5))

# #Q.5. Average order value per customer
# print(orders.groupby("customer_id")["amount"].mean().head(20))

# #Q.6. Total revenue by day
# print(orders.groupby("order_date")["amount"].sum())

# #Q.7. On which day was the highest revenue?
# daily_sales = orders.groupby("order_date")["amount"].sum()
# print(daily_sales.idxmax(), daily_sales.max())

# #Q.8. Revenue per category (Using pivot table)
# #Normal Method:
# print(print(orders.groupby("category")["amount"].sum()))

# #Using Pivot Table Method
# print(pd.pivot_table(orders, values="amount", index="category", aggfunc="sum"))


# #Q.9. Most expensive single product ordered (amount)
# print(orders.loc[orders["amount"].idxmax()])

# #Q.10. Crosstab: items ordered per category by day of week
# # Using Crosstab
# orders["day_name"] = orders["order_date"].dt.day_name()
# print(pd.crosstab(orders["day_name"], orders["category"], values=orders["quantity"], aggfunc="sum"))

# # Using Groupby
# orders["day_name"] = orders["order_date"].dt.day_name()
# result = (
#     orders
#     .groupby(["day_name", "category"])["quantity"]
#     .sum()
#     .unstack(fill_value=0)   # makes category into columns
# )
# print(result)

# #Q.11. Which customers spent more than 1000 total?
# print(orders.groupby("customer_id")["amount"].sum().loc[lambda x: x > 4000])

# #Q.12. Rank customers by total revenue
# print(orders.groupby("customer_id")["amount"].sum().rank(ascending=False, method="dense"))

#Explaination of Rank
# It assigns a ranking position to each value in a column.
# Ranking means ordering from highest to lowest (or lowest to highest).
# Parameter: ascending=False
# By default, ascending=True → smaller numbers get rank 1.
# With ascending=False → larger numbers get rank 1.
# Parameter: method="dense"
# Tells Pandas how to handle ties (when two values are equal).
# "dense" means:
# Equal values get the same rank


# #Q.13. Extract month from order_date and group revenue by month
# orders["month"] = orders["order_date"].dt.month
# print(orders.groupby("month")["amount"].sum())

# #Q.14. String ops: find all products containing "burger"
# #Method 1: If want all columns
# print(orders[orders["product_name"].str.contains("burger", case=False)])

# #Method 2: If want all selected columns
# print(orders.loc[orders["product_name"].str.contains("burger", case=False), ["order_id", "product_name"]])

# #Q.15. Advanced filtering: orders with both “Pizza” and “Drink” in same order
# order_check = orders.groupby("order_id")["category"].apply(lambda x: set(x))
# orders_with_pizza_drink = order_check[order_check.apply(lambda x: {"Food","Drink"}.issubset(x))].index
# print(orders[orders["order_id"].isin(orders_with_pizza_drink)])


# #Q.16. Merge with customers.csv and find top city by revenue
# merged = orders.merge(customers, on="customer_id")
# print(merged.groupby("city")["amount"].sum().sort_values(ascending=False).head(1))

# #Q.
# #Q.
# #Q.
# #Q.