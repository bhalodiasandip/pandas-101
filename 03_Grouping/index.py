import pandas as pd
euro12 = pd.read_csv("euro12.csv")

# #Q.1. Select Team + Cards
# print((euro12[["Team", "Yellow Cards", "Red Cards"]]).head())

# # Q.2. Number of teams
# print(euro12["Team"].nunique())

# # Q.3. Number of columns
# print(euro12.shape[1])

# # Q.4 Sort by Red then Yellow
# print(euro12.sort_values(["Red Cards", "Yellow Cards"], ascending=False))

# # Q.5. Mean Yellow Cards
# print(euro12["Yellow Cards"].mean())

# # Q.6 Teams with >6 goals
# print(euro12[euro12["Goals"] > 6][["Team", "Goals"]])

# # Q.7 Teams with exactly 2 goals
# print(euro12[euro12["Goals"] == 2][["Team", "Goals"]])

# # Q.8. Teams starting with G
# print(euro12[euro12["Team"].str.startswith("G")])

# # Q.9 First 7 columns
# print(euro12.iloc[:,:7].head())

# # Q.10 All except last 3
# print(euro12.iloc[:,:-3].head())

# # Q.11 Show Shooting Accuracy for England, Italy, Russia.
# print(euro12.loc[euro12["Team"].isin(["England", "Italy", "Russia"]),["Team","Shooting Accuracy"]])
# Here is the syntaxt explaination :  df.loc[row_selection, column_selection]

# # Q.12 Which team got the most Yellow Cards?
# Method: 1
# max_yellow = euro12["Yellow Cards"].max()
# print(euro12.loc[euro12["Yellow Cards"] == max_yellow,["Team","Yellow Cards"]])

# Method: 2
# cards = euro12[["Team", "Yellow Cards", "Red Cards"]]
# print(cards.loc[cards["Yellow Cards"].idxmax()])
# Expalination: .idxmax() → gives the index (row label) of the maximum value in that column.

# # Q.13 Which team had the highest Shooting Accuracy?
# print(euro12.loc[euro12["Shooting Accuracy"].idxmax(), ["Team", "Shooting Accuracy"]])

# # Q.14 Group by Red Cards → mean
# print(euro12.groupby("Red Cards").mean(numeric_only=True))

# # Q.15 Group by Group + Team
# print(euro12.groupby(["Group", "Team"]).mean(numeric_only=True))

# # Q.
# # Q.
# # Q.
