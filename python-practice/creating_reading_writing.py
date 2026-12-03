"""Kaggle Learn: Pandas - Creating, Reading, and Writing.

Converted from the Kaggle notebook into a standalone local script.
Place the Wine Reviews CSV beside this file as wine-reviews.csv to run section 4.
"""

from pathlib import Path

import pandas as pd

pd.set_option("display.max_rows", 5)

# 1. Create a DataFrame by hand.
fruits = pd.DataFrame({"Apples": [30], "Bananas": [21]})
print("1. Fruits:")
print(fruits)

# 2. Create a DataFrame with named rows.
fruit_sales = pd.DataFrame(
    {"Apples": [35, 41], "Bananas": [21, 34]},
    index=["2017 Sales", "2018 Sales"],
)
print("\n2. Fruit sales:")
print(fruit_sales)

# 3. Create a Series with a name and custom index.
ingredients = pd.Series(
    ["4 cups", "1 cup", "2 large", "1 can"],
    index=["Flour", "Milk", "Eggs", "Spam"],
    name="Dinner",
)
print("\n3. Ingredients:")
print(ingredients)

# 4. Read the Wine Reviews CSV. Kaggle's ../input path is not available locally.
wine_reviews_path = Path(__file__).with_name("wine-reviews.csv")
if wine_reviews_path.exists():
    reviews = pd.read_csv(wine_reviews_path, index_col=0)
    print("\n4. Wine reviews (first five rows):")
    print(reviews.head())
else:
    print(
        f"\n4. To load wine reviews, place the dataset at: {wine_reviews_path}"
    )

# 5. Create and save a DataFrame as a CSV file.
animals = pd.DataFrame(
    {"Cows": [12, 20], "Goats": [22, 19]},
    index=["Year 1", "Year 2"],
)
print("\n5. Animals:")
print(animals)

output_path = Path(__file__).with_name("cows_and_goats.csv")
animals.to_csv(output_path)
print(f"Saved animals data to {output_path}")
