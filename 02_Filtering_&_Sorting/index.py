import pandas as pd

# Small dataset for filtering & sorting
# data = {
#     "Name": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank"],
#     "Age": [25, 30, 35, 40, 28, 32],
#     "City": ["NY", "LA", "NY", "Chicago", "LA", "Chicago"],
#     "Salary": [50000, 60000, 55000, 65000, 62000, 58000]
# }

# df = pd.DataFrame(data)
# print(df)

# Q.1. Select rows where Age > 30
# print(df[df["Age"] > 30])

# Q.2. Select people from "LA"
# print(df[df["City"] == "LA"])

# Q.3. Combine two conditions: Age > 30 AND Salary > 55000
# print(df[(df["Age"] > 30) & (df["Salary"] > 55000)])

# Q.4. Sort by Age (ascending)
# print(df.sort_values("Age"))

# Q.5 Sort by Salary (descending)
# print(df.sort_values("Salary", ascending=False))

# Q.6. Sort by City then by Salary
# print(df.sort_values(["City", "Salary"]))

###########################################################################3

data = {
    "order_id": [1, 1, 2, 2, 3, 4, 4, 5],
    "item_name": ["Burrito", "Taco", "Burrito", "Salad", "Taco", "Burrito", "Chips", "Salad"],
    "quantity": [2, 1, 1, 2, 3, 1, 2, 1],
    "item_price": [8.5, 3.0, 8.5, 7.0, 3.0, 8.5, 2.5, 7.0]
}
df = pd.DataFrame(data)

# # Q.1. Select all rows where item is Burrito
# print(df[df["item_name"] == "Burrito"])

# # Q.2. Select all rows where quantity > 1
# print(df[df["quantity"] > 1])

# # Q.3. Filter with multiple conditions:
# print(df[(df["item_name"] == "Taco") & (df["quantity"] >= 2)])

# # Q.4. Sort by item_price ascending
# print(df.sort_values("item_price"))

# # Q.5 Sort by quantity descending
# print(df.sort_values("quantity", ascending=False))

# # Q.6 Sort first by item_name, then by quantity
# print(df.sort_values(["item_name", "quantity"]))

# # Q.7 Which order had the largest total value?
# df["total"] = df["quantity"] * df["item_price"]
# print(df.groupby("order_id")["total"].sum().sort_values(ascending=False))

# # Q.8 Sort by popular item (by quantity)?
# print(df.groupby("item_name")["quantity"].sum().sort_values(ascending=False))

# # Q.9 filter rows of the dataset where quantity equals the maximum quantity ordered
# max_qty = df["quantity"].max()
# print(df[df["quantity"] == max_qty])