## before the task

import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt


LEGO_history = pd.read_csv('LEGO.csv')
# print(LEGO_HISTORY.head(7))
# print(LEGO_HISTORY.shape)
lego = LEGO_history[
    (LEGO_history["date"] == LEGO_history["date"].max()) & # only most recent date
    (LEGO_history["pieceCount"].isna() == False) # exclude merchandising
    ].copy()

# Task 1: Extreme models
# How much does the most expensive current LEGO set cost? solved 
# Which set has the most parts?
# How much money do you have to spend to buy ALL current LEGO sets?
# Which one has the longest name?

print(lego.columns)
# most_expensive = lego[lego["price"] == lego["price"].max()]
# print(most_expensive)

# Which set has the most parts?
# most_parts = lego[lego['pieceCount'] == lego['pieceCount'].max()]
# print(most_parts['pieceCount'])

# How much money do you have to spend to buy ALL current LEGO sets?
# sum_money = lego['price'].sum()
# print(sum_money)

# Which one has the longest name?
# lego['nameLength'] = lego['name'].str.len()
# print(lego[lego['nameLength'] == lego['nameLength'].max()])


# Task 2: Sets per theme
# We want to determine the number of sets per topic group and organize the themes according to this number. The topic sizes should then also be visualized as a bar chart.

lego_themes= lego.groupby('ageRange').size().sort_values()

print(lego_themes)

lego_themes.plot.barh(figsize= (10,8))
plt.show()