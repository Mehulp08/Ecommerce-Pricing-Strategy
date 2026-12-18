
# ============================================================
# PROJECT: E-COMMERCE PRICING & DISCOUNT OPTIMIZATION
# FILE: 02_data_cleaning.py
# PURPOSE: Clean and prepare Amazon product dataset
# ============================================================


# 1. IMPORT REQUIRED LIBRARIES

import pandas as pd
import numpy as np
import os


# 2. DEFINE FILE PATHS

input_file = "amazon-products.csv"

output_folder = "data/processed"

os.makedirs(output_folder, exist_ok=True)


# 3. LOAD ORIGINAL DATASET

df = pd.read_csv(
    input_file,
    low_memory=False
)

print("=" * 60)
print("ORIGINAL DATASET INFORMATION")
print("=" * 60)

print("Original Shape:", df.shape)
print("Original Columns:", df.columns.tolist())


# 4. CREATE WORKING COPY

df_clean = df.copy()


# 5. STANDARDIZE COLUMN NAMES

df_clean.columns = (
    df_clean.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)


# 6. REMOVE UNNECESSARY INDEX COLUMN

df_clean = df_clean.drop(
    columns=["unnamed:_0"],
    errors="ignore"
)


# 7. REMOVE EXTRA SPACES FROM TEXT COLUMNS

text_columns = [
    "name",
    "main_category",
    "sub_category"
]

for column in text_columns:

    df_clean[column] = (
        df_clean[column]
        .astype("string")
        .str.strip()
    )


# 8. CLEAN ACTUAL PRICE

df_clean["actual_price"] = (
    df_clean["actual_price"]
    .astype("string")
    .str.replace(r"[₹,\s]", "", regex=True)
)

df_clean["actual_price"] = pd.to_numeric(
    df_clean["actual_price"],
    errors="coerce"
)


# 9. CLEAN DISCOUNT PRICE

df_clean["discount_price"] = (
    df_clean["discount_price"]
    .astype("string")
    .str.replace(r"[₹,\s]", "", regex=True)
)

df_clean["discount_price"] = pd.to_numeric(
    df_clean["discount_price"],
    errors="coerce"
)


# 10. CLEAN RATINGS

df_clean["ratings"] = pd.to_numeric(
    df_clean["ratings"],
    errors="coerce"
)


# 11. CLEAN NUMBER OF RATINGS

df_clean["no_of_ratings"] = (
    df_clean["no_of_ratings"]
    .astype("string")
    .str.replace(",", "", regex=False)
)

df_clean["no_of_ratings"] = pd.to_numeric(
    df_clean["no_of_ratings"],
    errors="coerce"
)


# 12. CHECK MISSING VALUES

print("\nMISSING VALUES BEFORE FILTERING")

print(df_clean.isnull().sum())


# 13. CHECK INVALID RATINGS

invalid_ratings = df_clean[
    df_clean["ratings"].notna() &
    ~df_clean["ratings"].between(1, 5)
]

print(
    "\nInvalid Ratings:",
    len(invalid_ratings)
)


# 14. CHECK INVALID PRICE RECORDS

invalid_prices = df_clean[
    (
        (df_clean["actual_price"] <= 0) |
        (df_clean["discount_price"] <= 0) |
        (df_clean["discount_price"] > df_clean["actual_price"])
    )
]

print(
    "Invalid Price Records:",
    len(invalid_prices)
)


# 15. REMOVE RECORDS WITH MISSING PRODUCT INFORMATION

df_clean = df_clean.dropna(
    subset=["name", "main_category", "sub_category"]
)

# 16. REMOVE INVALID PRICE RECORDS

df_clean = df_clean[
    (df_clean["actual_price"] > 0) &
    (df_clean["discount_price"] > 0) &
    (df_clean["discount_price"] <= df_clean["actual_price"])
].copy()


# 17. REMOVE INVALID RATINGS

df_clean = df_clean[
    df_clean["ratings"].isna() |
    df_clean["ratings"].between(1, 5)
].copy()


# 18. REMOVE INVALID RATING COUNTS

df_clean = df_clean[
    df_clean["no_of_ratings"].isna() |
    (df_clean["no_of_ratings"] >= 0)
].copy()


# 19. CHECK DUPLICATE PRODUCTS

print(
    "\nDuplicate Product Names:",
    df_clean.duplicated(
        subset=["name", "main_category", "sub_category"]
    ).sum()
)

# Do not automatically delete these records.
# We will investigate repeated product names separately.


# 20. CREATE DISCOUNT AMOUNT

df_clean["discount_amount"] = (
    df_clean["actual_price"] -
    df_clean["discount_price"]
)


# 21. CREATE DISCOUNT PERCENTAGE

df_clean["discount_percentage"] = (
    df_clean["discount_amount"] /
    df_clean["actual_price"]
) * 100


# 22. CREATE DEMAND PROXY

df_clean["demand_proxy"] = (
    df_clean["no_of_ratings"]
)


# 23. CREATE DISCOUNT BANDS

df_clean["discount_band"] = pd.cut(
    df_clean["discount_percentage"],
    bins=[-0.001, 20, 40, 60, 80, 100],
    labels=[
        "0-20%",
        "20-40%",
        "40-60%",
        "60-80%",
        "80-100%"
    ],
    include_lowest=True
)


# 24. CREATE PRICE BANDS

df_clean["price_band"] = pd.cut(
    df_clean["actual_price"],
    bins=[0, 500, 2000, 10000, float("inf")],
    labels=[
        "Under 500",
        "500-2000",
        "2000-10000",
        "10000+"
    ],
    right=False
)


# 25. CREATE CATEGORY AND SUBCATEGORY COLUMNS

df_clean["main_category"] = (
    df_clean["main_category"]
    .str.strip()
)

df_clean["sub_category"] = (
    df_clean["sub_category"]
    .str.strip()
)


# 26. CREATE PRODUCT DEMAND DATASET

df_demand = df_clean.dropna(
    subset=["ratings", "no_of_ratings"]
).copy()


# 27. EXPORT CLEANED DATASETS

df_clean.to_csv(
    os.path.join(
        output_folder,
        "amazon_cleaned.csv"
    ),
    index=False
)

df_demand.to_csv(
    os.path.join(
        output_folder,
        "amazon_demand_analysis.csv"
    ),
    index=False
)


# 28. EXPORT PARQUET FILE

df_clean.to_parquet(
    os.path.join(
        output_folder,
        "amazon_cleaned.parquet"
    ),
    index=False
)


# 29. FINAL DATASET SUMMARY

print("\n" + "=" * 60)
print("FINAL DATA CLEANING REPORT")
print("=" * 60)

print("Original Records:", len(df))

print("Cleaned Pricing Records:", len(df_clean))

print("Demand Analysis Records:", len(df_demand))

print(
    "Removed Records:",
    len(df) - len(df_clean)
)

print(
    "\nRemaining Missing Values:"
)

print(df_clean.isnull().sum())

print(
    "\nFinal Dataset Shape:",
    df_clean.shape
)

print(
    "\nTotal Categories:",
    df_clean["main_category"].nunique()
)

print(
    "\nAverage Discount:",
    round(df_clean["discount_percentage"].mean(), 2),
    "%"
)

print(
    "\nAverage Rating:",
    round(df_demand["ratings"].mean(), 2)
)

print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")

print("Files saved in:", output_folder)
