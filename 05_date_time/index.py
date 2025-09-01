import pandas as pd
import numpy as np

# Create a date range
dates = pd.date_range(start="2024-01-01", end="2024-03-31", freq="D")

# Generate random pollution data
np.random.seed(42)
data = {
    "date": dates,
    "pm25": np.random.randint(20, 150, len(dates)),
    "pm10": np.random.randint(30, 200, len(dates)),
    "so2": np.random.randint(5, 50, len(dates)),
}

df = pd.DataFrame(data)
# print(df.head())

# #Q.1. Convert the date column to datetime type
df["date"] = pd.to_datetime(df["date"])
# print(df.dtypes)

# #Q.2. Set date as the index
df = df.set_index("date")
# print(df.head())

# #Q.3. Select data for February 2024
# feb_data = df.loc["2024-02"]
# print(feb_data.head())

# #Q.4. Get the average pollution levels in January 2024
# jan_mean = df.loc["2024-01"].mean(numeric_only=True)
# print(jan_mean)

# #Q.5. Resample the data by week and compute the mean
# weekly_mean = df.resample("W").mean()
# print(weekly_mean.head())

# #Q.6. Get the maximum PM2.5 value per month
# monthly_max_pm25 = df["pm25"].resample("ME").max()
# print(monthly_max_pm25)

# #Q.7. Find the day with the highest PM10
# max_pm10_day = df["pm10"].idxmax()
# print(max_pm10_day, df.loc[max_pm10_day, "pm10"])

# #Q.8. Add a new column for the day of week
df["day_of_week"] = df.index.day_name()
# print(df.head())

# #Q.9. Filter data for weekends only
# weekends = df[df["day_of_week"].isin(["Saturday", "Sunday"])]
# print(weekends.head())

# #Q.10. Compute average pollution levels grouped by day of week
dow_mean = df.groupby("day_of_week")[["pm25", "pm10", "so2"]].mean()
print(dow_mean)