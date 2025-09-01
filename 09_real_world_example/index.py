import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Generate date range
dates = pd.date_range("2024-01-01", "2024-03-31", freq="B")  # Business days

np.random.seed(42)  # reproducibility

# Function to simulate stock prices
def generate_stock(symbol, start_price):
    n = len(dates)
    prices = start_price + np.cumsum(np.random.normal(0, 2, n))  # random walk
    high = prices + np.random.uniform(0, 3, n)
    low = prices - np.random.uniform(0, 3, n)
    open_ = prices + np.random.uniform(-1, 1, n)
    close = prices
    volume = np.random.randint(1e6, 5e6, n)
    return pd.DataFrame({
        "Date": dates,
        "Symbol": symbol,
        "Open": open_,
        "High": high,
        "Low": low,
        "Close": close,
        "Volume": volume
    })

# Generate for 3 stocks
aapl = generate_stock("AAPL", 175)
msft = generate_stock("MSFT", 320)
goog = generate_stock("GOOG", 140)

# Combine
stocks = pd.concat([aapl, msft, goog])
stocks = stocks.reset_index(drop=True)

#Generate CSV Output file
output_file = "stock_data.csv"

# Save to CSV
stocks.to_csv(output_file, index=False)

# print(f"Dataset written to {output_file}")
# print(stocks.head())

# #Q.Q1. Calculate daily returns for each stock.
stocks["Return"] = stocks.groupby("Symbol")["Close"].pct_change()
# print(stocks.head(5))

# #Q2. Find the most volatile stock (highest standard deviation of returns).
# volatility = stocks.groupby("Symbol")["Return"].std()
# most_volatile = volatility.idxmax()
# print(volatility)
# print("Most volatile stock:", most_volatile)

# #Q.3. Compute cumulative returns for each stock.
stocks["Cumulative_Return"] = (1 + stocks["Return"]).groupby(stocks["Symbol"]).cumprod()
# print(stocks.tail())

# #Q.4. Find the best performing stock (highest final cumulative return).
# final_returns = stocks.groupby("Symbol")["Cumulative_Return"].last()
# best_stock = final_returns.idxmax()
# print(final_returns)
# print("Best performing stock:", best_stock)

# #Q.5. Calculate 20-day moving average of Close price for each stock.
stocks["MA20"] = stocks.groupby("Symbol")["Close"].transform(lambda x: x.rolling(20).mean())
# print(stocks.head(25)) #For the first 19 rows (before 20 days), the result is NaN

# #Q.6. Identify days when stock closed above its 5-day moving average.
# stocks["Above_MA20"] = stocks["Close"] > stocks["MA20"]
# print(stocks[stocks["Above_MA20"] & (stocks["Symbol"]=="AAPL")].head())

# #Q.7. Calculate Bollinger Bands (20-day MA ± 2 std).
g = stocks.groupby("Symbol")["Close"]
# 20-day moving average (middle band)
stocks["BB_Mid"] = g.transform(lambda x: x.rolling(20).mean())
# 20-day rolling standard deviation
std20 = g.transform(lambda x: x.rolling(20).std())
# Upper and Lower bands
stocks["BB_Upper"] = stocks["BB_Mid"] + 2 * std20
stocks["BB_Lower"] = stocks["BB_Mid"] - 2 * std20
# print(stocks.head(25))


# #Q.8 Find correlation of daily returns between stocks.
# returns_wide = stocks.pivot(index="Date", columns="Symbol", values="Return")
# correlation = returns_wide.corr()
# print(correlation)

# #Q.9 On which date did AAPL have the highest trading volume?
# aapl_high_vol = stocks[stocks["Symbol"]=="AAPL"].sort_values("Volume", ascending=False).head(1)
# print(aapl_high_vol[["Date","Volume"]])

# #Q.10. Compare average return of each stock.
# avg_returns = stocks.groupby("Symbol")["Return"].mean()
# print(avg_returns)

# #Q.11 Visualization

# Plot cumulative returns
# returns_wide = stocks.pivot(index="Date", columns="Symbol", values="Cumulative_Return")
# returns_wide.plot(figsize=(10,6))
# plt.title("Cumulative Returns of Stocks")
# plt.ylabel("Cumulative Growth")
# plt.show()

# Plot Bollinger Bands for AAPL
aapl = stocks[stocks["Symbol"]=="AAPL"].set_index("Date")
plt.figure(figsize=(10,6))
plt.plot(aapl["Close"], label="Close")
plt.plot(aapl["BB_Mid"], label="MA20")
plt.plot(aapl["BB_Upper"], label="Upper Band", linestyle="--")
plt.plot(aapl["BB_Lower"], label="Lower Band", linestyle="--")
plt.fill_between(aapl.index, aapl["BB_Lower"], aapl["BB_Upper"], color="lightgray", alpha=0.3)
plt.title("AAPL Bollinger Bands")
plt.legend()
plt.show()
# # plt.fill_between(...)
# # A Matplotlib function.
# # It “fills” the area between two curves.
# # Useful for shading ranges, like Bollinger Bands, confidence intervals, etc.
# # syntax: matplotlib.pyplot.fill_between(
# #     x, y1, y2=0, 
# #     where=None, 
# #     interpolate=False, 
# #     step=None, 
# #     *, data=None, 
# #     **kwargs
# # )
# # Parameters
# # x
# # Array-like (x-coordinates, e.g., dates or numbers).
# # y1
# # Lower curve (or just the curve if y2=0).
# # y2 (optional, default = 0)
# # Upper curve.
# # If omitted, the area is filled between y1 and the x-axis.

# where Boolean array to decide where to fill.
# Example: where=(y1 > y2) fills only where condition is True.
# color, alpha, label, etc.
# Standard style options.

# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
