import numpy as np
import pandas as pd

rng = np.random.default_rng(seed=42)
n = 100

trips = pd.DataFrame({
    "customer_id": 1000000 + rng.integers(low=0, high=50, size=n),
    "date": pd.Timestamp('2024-01-01') + pd.to_timedelta(rng.integers(low=0, high=366, size=n), unit='D'),
    "start location": rng.choice(["Town Hall", "Schloss Johannisburg", "Park Schönbusch", "Pompejanum", "Public Library", "University"], size=n),
    "end location": rng.choice(["Town Hall", "Schloss Johannisburg", "Park Schönbusch", "Pompejanum", "Public Library", "University"], size=n),
    "minutes": rng.exponential(scale=50, size=n).round().astype(int)
})

##a) What is the duration of the longest trip?

# print(trips['minutes'].max())

#b) How many trips ended at the castle "Schloss Johannisburg"?

# print(trips[trips['end location'] == "Schloss Johannisburg"]['end location'].count())

# c) What is the average duration of round trips, i.e. of trips with identical start and end location?

# round_trip = trips[trips['start location'] == trips['end location']]


# print(round_trip['minutes'].mean())

#d) What is the number of unique end locations?

# print(len(trips.groupby('end location').size()))

# e) Show all the trips of the top customers, i.e. of those people having the highest number of rows. For this:

# Find out the number of trips for each customer and build a dataframe containing this information.
# Enrich trips by joining it with the dataframe from the first step.
# Select the rows with the highest values.

# num_rentals = trips.groupby("customer_id").size().reset_index(name="num_trips")

# trips = pd.merge(trips, num_rentals, on= "customer_id", how= "inner", indicator= True)
# trips.sort_values(by= ['num_trips'], ascending= False, inplace= True, ignore_index= True)
# print(trips.head())


# LEGO again
# Start by reading in the file LEGO.csv. Then exclude merchandising products, i.e. the number of contained pieces should be at least one.

import pandas as pd


lego = pd.read_csv('LEGO.csv')

# lego = lego[lego['pieceCount'] > 1].reset_index(drop= True)

# Task 1: Number of sets in each webscrape
# The dataset contains several webscrapes from different years. Find out whether the number of sets has generally stayed constant over time or whether there are more sets now than in the past.
# lego_scrapes_date = lego.groupby('date').size().reset_index(name= "count of scrapes")
# lego_scrapes_date.plot.bar()

# Task 2: Identify specific models
# Your nephew's birthday is coming up. Since he loves playing police, you want to find all current models that contain the word "Polizei" in the name and cost at most 30€.
# (Note that the name is of type str. A reference of str-specific functions can be found here: https://pandas.pydata.org/docs/reference/series.html#string-handling Since the name should contain a specific word, you might easily guess the correct function.)

# nephew_lego = lego[(lego['name'].str.contains('Polizei')) & (lego['price'] <= 30)]
# print(nephew_lego)


# Task 3
# Which models are brand new to the product range, i.e. which sets occur only in the most recent webscrape?

latest_lego = lego[lego['date'] == lego['date'].max()]['name'].reset_index(drop= True, name= "model name")
print(latest_lego)