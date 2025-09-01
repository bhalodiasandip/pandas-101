import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
euro12 = pd.read_csv("Euro_2012_stats.csv")

# Quick check
# print(euro12.head(3))

# # Q.1. Plot the number of goals scored by each team
# goals = euro12[['Team', 'Goals']]

# # Plot
# goals.plot(x='Team', y='Goals', kind='bar', figsize=(12,6), legend=False)
# plt.title("Goals Scored by Each Team - Euro 2012")
# plt.ylabel("Goals")
# plt.xticks(rotation=45)
# plt.show()

# # Q.2. Plot the number of yellow cards by team
# yellow = euro12[['Team', 'Yellow Cards']].set_index('Team')

# yellow.sort_values(by="Yellow Cards", ascending=False).plot(
#     kind='bar', figsize=(12,6), color='gold', legend=False
# )
# plt.title("Yellow Cards by Team - Euro 2012")
# plt.ylabel("Yellow Cards")
# plt.show()

# # Q.3. Histogram of Yellow Cards
# plt.hist(euro12['Yellow Cards'], bins=8, color='orange', edgecolor='black')
# plt.title("Distribution of Yellow Cards")
# plt.xlabel("Yellow Cards")
# plt.ylabel("Frequency")
# plt.show()

# # Q.4. Compare Average Yellow Cards for Teams Scoring More Than 6 Goals vs. Others
# more_than_6 = euro12[euro12['Goals'] > 6]['Yellow Cards']
# others = euro12[euro12['Goals'] <= 6]['Yellow Cards']

# print(more_than_6)
# print(others)
# plt.boxplot([more_than_6, others], tick_labels=['> 6 Goals', '≤ 6 Goals'])
# plt.title("Yellow Cards Distribution")
# plt.ylabel("Yellow Cards")
# plt.show()


# # Q.5. Scatter Plot: Fouls Committed vs. Yellow Cards
# plt.scatter(euro12['Fouls Committed'], euro12['Yellow Cards'], color='red')
# plt.title("Fouls vs Yellow Cards")
# plt.xlabel("Fouls Committed")
# plt.ylabel("Yellow Cards")

# # Add team labels for clarity
# for i, team in enumerate(euro12['Team']):
#     plt.text(euro12['Fouls Committed'][i]+0.2, euro12['Yellow Cards'][i]+0.2, team, fontsize=8)

# plt.show()