## practice for the lecture 3 notes
##creating  a dataframe using pandas instead of reading one
# import pandas as pd

# ucl_winner = pd.DataFrame({

#     "Year": [2021, 2022, 2023, 2024, 2025, 2026],
#     "Team": ['Real Madrid', 'Liverpool','Real Madrid', 'Man City', 'PSG', 'PSG'],
#     "Coach": ['Ancelotti', 'Klopp', 'Ancelotti', 'Pep', 'Luis', 'Luis']
# })




#getting a certain column
# print(ucl_winner['Team'])
#print(ucl_winner.loc[:,'Coach'])

# ucl_winner.set_index('Team', inplace= True, drop= False)
# ucl_winner.reset_index(inplace= True, drop= True)
# print(ucl_winner)

# import pandas as pd

# s1 = pd.Series([1,2,3,4,5], index= ['a','b','c','d','e'])
# s2 = pd.Series([6,7,8,9,10], index= ['c','b','a','e','d'])

# s3 = s1 + s2 
# print(s3)

# import pandas as pd

# df = pd.read_csv('planets.csv')
# # print(df)
# print(df.info())
# # print(df.describe())


## selecting columns in pandas

# print(ucl_winner[(ucl_winner['Year'] <= '2022') & (ucl_winner['Team'] == ("Real Madrid"))])

# dropped= ucl_winner.drop(columns=['Year'])
# ucl_winner.rename(columns= {'Team': 'Winner'}, inplace= True)
# print(ucl_winner)

# import matplotlib
# matplotlib.use("TkAgg")

# import matplotlib.pyplot as plt

# ax = starwars.plot.bar(
#     x="name",
#     y="height",
#     title="Star Wars",
#     legend=False
# )

# ax.set_ylabel("Height")
# plt.tight_layout()
# plt.show()

# ucl_winner.sort_values(by=['Team','Year'], ignore_index=True, inplace=True, ascending=[True,False])
# ucl_winner.reset_index(drop= True, inplace= True)
# print(ucl_winner)

# starwars = pd.read_csv('starwars.csv')
# planets= pd.read_csv('planets.csv')

# planets = planets.rename(columns={'name': 'homeworld'})
# characters = starwars[['name', 'homeworld']]

# merged= pd.merge(planets, characters, on='homeworld', how= 'outer', indicator= True)
# avg_diameter= merged['diameter'].mean()
# merged['diameter'] = merged['diameter'].fillna(avg_diameter,inplace=True)
# merged.fillna({'terrain': 'unknown'}, inplace= True)
# print(merged)

# appended= pd.concat([planets, starwars], ignore_index= True)
# print(appended)

import pandas as pd

students = pd.read_csv("TH-Aschaffenburg.csv")
small = students[
    students["degree program"].isin(["BW", "SD", "EIT"]) &
    (students["year"] >= "WS 20/21")
    ].drop(columns="students").reset_index(drop=True)

small_wide = small.pivot(index="year", columns="degree program", values="freshmen")
small_wide.reset_index().melt(id_vars="year", value_name="freshmen")

print(small_wide)