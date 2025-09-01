import pandas as pd
url = "https://raw.githubusercontent.com/justmarkham/DAT8/master/data/chipotle.tsv"
chipo = pd.read_csv(url, sep='\t')

# # Check the first 10 entries
# print(chipo.head(10))

# # Number of observations in the dataset
# print(chipo.shape[0])

# # Number of columns
# print(chipo.shape[1])

# Names of all the columns
# print(chipo.columns)

# # Dataset indexing
# print(chipo.index)

# Most ordered item
# c = chipo.groupby('item_name').sum(numeric_only=True)
# c = c.sort_values('quantity', ascending=False)
# print(c.head(10))

# 10. Most ordered item in choice description
# chipo.groupby('choice_description')['quantity'].sum().sort_values(ascending=False).head(1)

# 11. How many items were ordered in total?
# print(chipo['quantity'].sum())

# 12. Turn the item_price into a float
# Remove the '$' and convert
chipo['item_price'] = chipo['item_price'].str.replace('$', '', regex=False).astype(float)
# print(chipo.head(5))

# 13. Check new dtype
# print(chipo.dtypes)

# 14. Revenue for the period
# print((chipo['quantity'] * chipo['item_price']).sum())


# 15. How many orders were made in the period?
# print(chipo['order_id'].nunique())

# # 16. Average revenue per order
# order_revenue = (chipo['quantity'] * chipo['item_price']).groupby(chipo['order_id']).sum()
# print(order_revenue) # here order_revenue dtype is series. 
# # pandas Series (think of it like a labeled 1D array).
# # It is not a NumPy array, but you can convert it with .to_numpy() if needed.
# #print(order_revenue.to_numpy())
# print(order_revenue.mean())

# 17. How many different items were sold?
print(chipo['item_name'].nunique())
# .nunique() stands for “number of unique values”.
# It counts how many distinct values exist in a Series or DataFrame.