import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme()

cars = pd.read_csv("cars.csv", sep=";")

# cars.sort_values('range km' ,inplace= True, ascending= False)
# print(cars.head())\

#Which cars have the highest range per Euro spent?

# cars["range per euro"] = cars["range km"] / cars["price euro"]

# print(cars.sort_values("range per euro", ascending= False).head())

# Analyze the column seats. Which type occurs more often in the dataset. Visualize this somehow.

# seats= cars.groupby('seats').size()

# fig, ax = plt.subplots(figsize=(7, 3))
# sns.countplot(cars, x="seats", ax=ax)
# plt.show()


