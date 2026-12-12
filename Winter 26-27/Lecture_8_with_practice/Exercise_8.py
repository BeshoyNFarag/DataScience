import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

sns.set_theme()

df = pd.DataFrame({
    "x":[-2, 1, 4, 7, 10],
    "y":[10, 3, 1, 4, 7]
})

# fig, ax = plt.subplots(figsize=(5, 3))
# sns.scatterplot(df, x="x", y="y")

# plt.show()

##first we create the ploy function

poly = PolynomialFeatures(degree=2, include_bias= False)


x_poly= poly.fit_transform(df[["x"]])

model = LinearRegression()
poly_model= model.fit(x_poly, df["y"])

new_x = np.linspace(start= -2.5, stop=10, num= 50)
new_x_data= poly.fit_transform(pd.DataFrame({"x": new_x}))

new_y= poly_model.predict(new_x_data)



fig, ax = plt.subplots(figsize=(5, 3))

sns.scatterplot(df, x="x", y="y")
sns.lineplot(x=new_x, y= new_y, color= "red")

plt.show()