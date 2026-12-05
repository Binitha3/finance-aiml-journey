"""Kaggle Learn: Pandas - Summary Functions and Maps.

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

    # Review data overview.
    print("First five reviews:")
    print(reviews.head())
    print("\nSummary of numeric columns:")
    print(reviews.describe())

    # 1. Median score.
    median_points = reviews.points.median()
    print(f"\nMedian review score: {median_points}")

    # 2. Countries represented in the dataset.
    countries = reviews.country.unique()
    print("\nCountries:")
    print(countries)

    # 3. Number of reviews from each country.
    reviews_per_country = reviews.country.value_counts()
    print("\nReviews per country:")
    print(reviews_per_country)

    # 4. Center prices by subtracting the mean price.
    centered_price = reviews.price - reviews.price.mean()
    print(f"\nMean-centered prices (first five):\n{centered_price.head()}")

    # 5. Find the wine with the highest points-to-price ratio.
    value_reviews = reviews.dropna(subset=["points", "price"]).copy()
    value_reviews = value_reviews[value_reviews.price > 0]
    bargain_idx = (value_reviews.points / value_reviews.price).idxmax()
    bargain_wine = value_reviews.loc[bargain_idx, "title"]
    print(f"\nBest bargain wine: {bargain_wine}")

    # 6. Count reviews whose descriptions include each word.
    descriptions = reviews.description.fillna("")
    n_trop = descriptions.map(lambda desc: "tropical" in desc).sum()
    n_fruity = descriptions.map(lambda desc: "fruity" in desc).sum()
    descriptor_counts = pd.Series(
        [n_trop, n_fruity], index=["tropical", "fruity"]
    )
    print("\nDescriptor counts:")
    print(descriptor_counts)

    # 7. Assign star ratings, with Canadian wines receiving three stars.
    def stars(row):
        if row.country == "Canada":
            return 3
        if row.points >= 95:
            return 3
        if row.points >= 85:
            return 2
        return 1

    star_ratings = reviews.apply(stars, axis="columns")
    print("\nStar ratings (first five):")
    print(star_ratings.head())
