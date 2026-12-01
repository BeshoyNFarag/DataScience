# import pandas as pd

# df = pd.read_excel("world_population_excel_workbook.xlsx")

# selected_countries = ["Colombia", "Egypt", "Palestine", "Syria", "Brazil", "Lebanon"]

# print((df[df["Country"].str.contains("United")]).loc[:,"Country"])



# import pandas as pd

# df = pd.read_csv("starwars.csv")
# df = df.set_index( "name",drop= False)
# df = df.filter(items= ["name", "sex", "homeworld"])
# print(df)

# import pandas as pd

# df = pd.read_csv("starwars.csv")

# df = df.sort_values(by= "mass", ascending= False)
# print(df)


# import pandas as pd

# df = pd.read_excel("world_population_excel_workbook.xlsx")
# df.set_index(["Continent", "Country"], inplace= True)
# df.sort_index(inplace= True)

# print(df.loc['Africa', 'Egypt'])


import pandas as pd

df = pd.read_excel("world_population_excel_workbook.xlsx", sheet_name="world_population")
print(df)
df = df.groupby("Continent")

# print(df.mean(numeric_only=True))
# print(df.count())
print(df.min())