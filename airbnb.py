"""Combine three Airbnb datasets and summarize the 2019 NYC listings."""

# %% Load CSV, TSV and Excel sources.
from pathlib import Path

import pandas as pd

data_dir = Path(__file__).resolve().parent
prices = pd.read_csv(data_dir / "airbnb_price.csv")
reviews = pd.read_csv(data_dir / "airbnb_last_review.tsv", sep="\t")
rooms = pd.read_excel(data_dir / "airbnb_room_type.xlsx")

# %% Validate the listing keys before combining the sources.
for name, frame in [("prices", prices), ("reviews", reviews), ("rooms", rooms)]:
    if frame["listing_id"].isna().any() or not frame["listing_id"].is_unique:
        raise ValueError(f"{name}: listing_id must be unique and non-null.")

if not (set(prices["listing_id"]) == set(reviews["listing_id"]) == set(rooms["listing_id"])):
    raise ValueError("The source files contain different sets of listings.")

airbnb = pd.merge(prices, rooms, on="listing_id", validate="one_to_one")
airbnb = pd.merge(airbnb, reviews, on="listing_id", validate="one_to_one")

# %% Clean prices, parse dates and standardize room categories.
airbnb["price"] = (
    airbnb["price"].str.replace(" dollars", "", regex=False).astype(int)
)
airbnb["last_review"] = pd.to_datetime(
    airbnb["last_review"], format="%B %d %Y"
)
airbnb["room_type"] = (
    airbnb["room_type"].str.strip().str.lower().astype("category")
)

# %% Produce the one-row DataFrame required by the project.
first_reviewed = airbnb["last_review"].min()
last_reviewed = airbnb["last_review"].max()
nb_private_rooms = int(airbnb["room_type"].eq("private room").sum())
avg_price = round(airbnb["price"].mean(), 2)

review_dates = pd.DataFrame({
    "first_reviewed": [first_reviewed],
    "last_reviewed": [last_reviewed],
    "nb_private_rooms": [nb_private_rooms],
    "avg_price": [avg_price],
})

print(review_dates.to_string(index=False))
