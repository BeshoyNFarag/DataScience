import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import seaborn as sns

# fuck it we ball bro

# moore= pd.read_csv("microprocessors.csv")

# moore["transistor_log"]= np.log2(moore["transistor_count"])


# sns.scatterplot(data= moore, x= moore["year"], y= moore["transistor_log"])
# moore_model = LinearRegression()
# moore_model.fit(moore[["year"]], moore["transistor_log"])
# print("intercept: ", moore_model.intercept_)
# print("slope: ", moore_model.coef_[0])


# plt.show()\

#fuck it we still ball bro

# usb = pd.DataFrame({
#     "capacity": [16, 32, 64, 128, 256], 
#     "price": [6, 6.5, 8.5, 14, 28]
# })

# fig, ax = plt.subplots(figsize=(10, 6))
# ax.scatter(usb["capacity"], usb["price"])


# usb_model= LinearRegression()
# usb_model.fit(usb[["capacity"]], usb["price"])


# ax.axline(xy1=(0, usb_model.intercept_), slope= usb_model.coef_[0], color= "red")
# ax.set(xlim=0, ylim=0)

# plt.show()

## fuck it we still balling

# TIPS data set
# Modeling the relationship between total bill amount and tip amount using linear regression.

# tips= pd.read_csv("tips.csv")
# fig, ax= plt.subplots(1,2,figsize= (10,4))

# ax[0].scatter (tips["total_bill"],tips["tip"])
# tips_model= LinearRegression()

# tips_model.fit(tips[["total_bill"]], tips["tip"])
# slope= tips_model.coef_[0]
# intercept= tips_model.intercept_

# ax[0].axline(xy1= (0, intercept), slope= slope, color= 'red')
# ax[0].set(xlim=0, ylim=0)


# predicted_tips= tips_model.predict(tips[["total_bill"]])
# residual= tips["tip"] - predicted_tips

# ax[1].scatter(tips["total_bill"], residual)
# ax[1].axline(xy1= (0,0), slope=0, color= "red")


# plt.show()


##fuck we still balling