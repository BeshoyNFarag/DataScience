import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# x = np.linspace(0, 2 * np.pi, 50)
# y = np.sin(x)

# fig, (ax1,ax2) = plt.subplots(2,1) # a figure with a single axes
# ax1.plot(x, y, color = "green")
# ax2.scatter(x,y, color= "brown")
# plt.show()

# tips = pd.read_csv("tips.csv", sep=";")

# x=  np.linspace(0, 2 * np.pi, 50)
# y= np.sin(x)

# fig, ax = plt.subplots(figsize= (5,5), layout= "constrained")

# ax.scatter(x,y, color= 'black')
# plt.show()


tips = pd.read_csv("tips.csv")
# fig, ax = plt.subplots(figsize= (6,3), layout= "constrained")

# ax.hist(tips["total_bill"], bins= 20, facecolor= "blue",edgecolor= "black",alpha= 0.75 )

# ax.set_xlabel("total bill")
# ax.set_ylabel("frequency")
# ax.set_title("frequence of each payment")
# ax.set_axisbelow(True)
# ax.yaxis.grid(linestyle="dashed")

# tips["day"]= pd.Categorical(tips["day"], categories= ["Thur", "Fri", "Sat", "Sun"], ordered= True)
# data = tips.value_counts("day").sort_index()
# print(data)

# ax.bar(x= tips["day"], y= tips["tip"])

# fig, ax = plt.subplots(figsize= (6,3), layout= "constrained")

# for time_val in tips["time"].unique():
#     df= tips[tips["time"] == time_val]
#     ax.scatter(df["total_bill"], df["tip"], alpha= 0.4 ,label= time_val)


# ax.set_xlabel("total bill")
# ax.set_ylabel("tip")
# ax.set_title("tips per meal")
# ax.legend()
# plt.show()

import seaborn as sns


# fix, ax = plt.subplots()
# sns.catplot(
#     data=tips,
#     x="day",
#     y="total_bill",
#     col= "smoker"
# )

ax= tips.plot.hist(
    column="total_bill",
    figsize=(4, 5)
)

plt.show()