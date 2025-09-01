import pandas as pd
import matplotlib.pyplot as plt

wind = pd.read_csv("Wind_Stats.csv")

# #Q.1. Fix the date
# Fix year (two-digit year needs +1900)

wind['date'] = pd.to_datetime(dict(year=wind['Yr']+1900,
                                   month=wind['Mo'],
                                   day=wind['Dy']))

# print(wind.head())

# #Q.2. Number of missing values
# print(wind.isnull().sum().sum())

# #Q.3. Replace missing values with 0
wind = wind.fillna(0)
# print(wind.isnull().sum().sum()) #this will gives now 0 NaN as they are replaced.

# #Q.4. Mean windspeed (all locations, all times)
# print(wind.iloc[:, 3:15].mean().mean())

# #Q.5. Mean windspeed for each location
# print(wind.iloc[:, 3:15].mean())

# #Q.6. Mean windspeed for each day (across stations)
# print(wind.iloc[:, 3:15].mean(axis=1).head())

# #Q.7. Min and Max windspeed
# print("Min:", wind.iloc[:, 3:15].min().min())
# print("Max:", wind.iloc[:, 3:15].max().max())

# #Q.8. Average windspeed in January for each location
# print(wind.loc[wind['date'].dt.month == 1].iloc[:, 3:15].mean())

# #Q.9. Downsample to annual frequency
# print(wind.set_index('date').resample('Y').mean().iloc[:, :12].head())
# Annual mean windspeed only for station columns
# annual_means = (wind.set_index('date')
#                     .resample('YE')[wind.columns[3:15]]
#                     .mean())
# print(annual_means.head())


# #Q.10. Downsample to monthly frequency
# monthly_means = (wind.set_index('date')
#                     .resample('ME')[wind.columns[3:15]]
#                     .mean())
# print(monthly_means.head())

# #Q.11. Downsample to weekly frequency
# weekly_means = (wind.set_index('date')
#                     .resample('W')[wind.columns[3:15]]
#                     .mean())
# print(weekly_means.head())

# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
# #Q.
# #Q.