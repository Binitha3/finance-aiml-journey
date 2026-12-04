"""Kaggle Learn: Pandas Chapter 2 - Indexing, Selecting, and Assigning.

Place the Wine Reviews CSV beside this file as
wine-reviews-130k-v2.csv to run the examples.
"""

from pathlib import Path

import pandas as pd

pd.set_option("display.max_rows", 5)

reviews_path = Path(__file__).with_name("wine-reviews-130k-v2.csv")

if not reviews_path.exists():
    print(
        "Wine Reviews data file not found. Place "
        f"'wine-reviews-130k-v2.csv' beside this script: {reviews_path.parent}"
    )
else:
    reviews = pd.read_csv(reviews_path, index_col=0)

    # Overview of the dataset.
    print("First five wine reviews:")
    print(reviews.head())

    # 1. Select the description column.
    desc = reviews["description"]

    # 2. Select the first description.
    first_description = reviews.description.iloc[0]

    # 3. Select the first row.
    first_row = reviews.iloc[0]

    # 4. Select the first 10 descriptions.
    first_descriptions = reviews.description.iloc[:10]

    # 5. Select rows with index labels 1, 2, 3, 5, and 8.
    indices = [1, 2, 3, 5, 8]
    sample_reviews = reviews.loc[indices]

    # 6. Select four location columns for specific index labels.
    cols = ["country", "province", "region_1", "region_2"]
    indices = [0, 1, 10, 100]
    df = reviews.loc[indices, cols]

    # 7. Select country and variety for the first 100 records.
    cols = ["country", "variety"]
    df = reviews.loc[:99, cols]

    # 8. Filter reviews for wines from Italy.
    italian_wines = reviews[reviews.country == "Italy"]

    # 9. Filter 95+ point wines from Australia or New Zealand.
    top_oceania_wines = reviews.loc[
        (reviews.country.isin(["Australia", "New Zealand"]))
        & (reviews.points >= 95)
    ]

    print("\nFirst description:")
    print(first_description)
    print("\nFirst 10 descriptions:")
    print(first_descriptions)
    print("\nSelected sample reviews:")
    print(sample_reviews)
    print("\nSelected location columns:")
    print(reviews.loc[[0, 1, 10, 100], ["country", "province", "region_1", "region_2"]])
    print("\nFirst 100 countries and varieties:")
    print(df)
    print("\nItalian wine reviews:")
    print(italian_wines.head())
    print("\nTop Oceania wines:")
    print(top_oceania_wines.head())
