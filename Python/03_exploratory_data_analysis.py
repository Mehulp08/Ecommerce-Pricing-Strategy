
# ============================================================
# PROJECT: E-COMMERCE PRICING & DISCOUNT OPTIMIZATION
# FILE: 03_exploratory_data_analysis.py
# PURPOSE: Exploratory Data Analysis
# DATASET: Amazon India - 490K+ cleaned records
# ============================================================


# 1. IMPORT LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os


# 2. SET VISUALIZATION STYLE

sns.set_theme(style="whitegrid")

plt.rcParams["figure.figsize"] = (12, 6)

# Create output folders

os.makedirs("reports/charts", exist_ok=True)
os.makedirs("reports/tables", exist_ok=True)


# 3. LOAD CLEANED DATASETS

df = pd.read_csv(
    "data/processed/amazon_cleaned.csv"
)

df_demand = pd.read_csv(
    "data/processed/amazon_demand_analysis.csv"
)

print("=" * 65)
print("E-COMMERCE PRICING - EXPLORATORY DATA ANALYSIS")
print("=" * 65)

print("Pricing Dataset:", df.shape)
print("Demand Dataset:", df_demand.shape)


# ============================================================
# ANALYSIS 1: CATEGORY-WISE DISCOUNT ANALYSIS
# ============================================================

print("\n1. CATEGORY-WISE ANALYSIS")

category_summary = df.groupby(
    "main_category"
).agg(
    product_count=("name", "count"),
    avg_discount=("discount_percentage", "mean"),
    median_discount=("discount_percentage", "median"),
    median_actual_price=("actual_price", "median")
).reset_index()

# Calculate demand and rating metrics

category_demand = df_demand.groupby(
    "main_category"
).agg(
    median_rating_count=("no_of_ratings", "median"),
    average_rating=("ratings", "mean")
).reset_index()

category_summary = category_summary.merge(
    category_demand,
    on="main_category",
    how="left"
)

# Sort categories by median discount

category_summary = category_summary.sort_values(
    by="median_discount",
    ascending=False
)

print("\nCATEGORY SUMMARY")
print(category_summary.to_string(index=False))

category_summary.to_csv(
    "reports/tables/category_summary.csv",
    index=False
)


# CATEGORY DISCOUNT BAR CHART

plt.figure(figsize=(14, 8))

sns.barplot(
    data=category_summary,
    x="median_discount",
    y="main_category"
)

plt.title("Category-wise Median Discount")
plt.xlabel("Median Discount Percentage")
plt.ylabel("Product Category")

plt.tight_layout()

plt.savefig(
    "reports/charts/category_discount.png",
    dpi=300
)

plt.show()


# BUSINESS INTERPRETATION:
# Identify categories offering the deepest discounts.
# Compare their median rating counts to understand
# whether high discounts are associated with popularity.


# ============================================================
# ANALYSIS 2: DISCOUNT VS DEMAND
# ============================================================

print("\n2. DISCOUNT VS DEMAND ANALYSIS")

discount_order = [
    "0-20%",
    "20-40%",
    "40-60%",
    "60-80%",
    "80-100%"
]

discount_demand = df_demand.groupby(
    "discount_band",
    observed=False
).agg(
    product_count=("name", "count"),
    median_demand=("no_of_ratings", "median"),
    average_demand=("no_of_ratings", "mean")
).reset_index()

discount_demand["discount_band"] = (
    discount_demand["discount_band"].astype(str)
)

discount_demand["discount_band"] = pd.Categorical(
    discount_demand["discount_band"],
    categories=discount_order,
    ordered=True
)

discount_demand = discount_demand.sort_values(
    "discount_band"
)

print("\nDISCOUNT VS DEMAND")
print(discount_demand.to_string(index=False))

discount_demand.to_csv(
    "reports/tables/discount_vs_demand.csv",
    index=False
)


# DISCOUNT VS DEMAND LINE CHART

plt.figure(figsize=(10, 6))

sns.lineplot(
    data=discount_demand,
    x="discount_band",
    y="median_demand",
    marker="o",
    linewidth=2
)

plt.title("Discount Percentage vs Median Rating Count")

plt.xlabel("Discount Band")
plt.ylabel("Median Number of Ratings")

plt.tight_layout()

plt.savefig(
    "reports/charts/discount_vs_demand.png",
    dpi=300
)

plt.show()


# BUSINESS INTERPRETATION:
# Compare median rating counts across discount bands.
# Look for the band where demand proxy increases or declines.


# ============================================================
# ANALYSIS 3: DISCOUNT VS CUSTOMER RATINGS
# ============================================================

print("\n3. DISCOUNT VS CUSTOMER RATINGS")

discount_quality = df_demand.groupby(
    "discount_band",
    observed=False
).agg(
    average_rating=("ratings", "mean"),
    median_rating=("ratings", "median"),
    product_count=("name", "count")
).reset_index()

print("\nDISCOUNT VS QUALITY")
print(discount_quality.to_string(index=False))

discount_quality.to_csv(
    "reports/tables/discount_vs_quality.csv",
    index=False
)


# DISCOUNT VS RATING BAR CHART

plt.figure(figsize=(10, 6))

sns.barplot(
    data=discount_quality,
    x="discount_band",
    y="average_rating"
)

plt.title("Average Customer Rating by Discount Band")

plt.xlabel("Discount Band")
plt.ylabel("Average Rating")

plt.ylim(0, 5)

plt.tight_layout()

plt.savefig(
    "reports/charts/discount_vs_quality.png",
    dpi=300
)

plt.show()


# ============================================================
# ANALYSIS 4: CORRELATION ANALYSIS
# ============================================================

print("\n4. CORRELATION ANALYSIS")

correlation_data = df_demand[
    [
        "discount_percentage",
        "ratings",
        "no_of_ratings"
    ]
].corr(method="spearman")

print("\nSPEARMAN CORRELATION MATRIX")
print(correlation_data)

correlation_data.to_csv(
    "reports/tables/correlation_matrix.csv"
)


# CORRELATION HEATMAP

plt.figure(figsize=(9, 6))

sns.heatmap(
    correlation_data,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Between Discount, Rating and Demand Proxy")

plt.tight_layout()

plt.savefig(
    "reports/charts/correlation_heatmap.png",
    dpi=300
)

plt.show()


# DISCOUNT VS RATING SCATTER PLOT

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=df_demand.sample(
        n=min(10000, len(df_demand)),
        random_state=42
    ),
    x="discount_percentage",
    y="ratings",
    alpha=0.35
)

plt.title("Discount Percentage vs Customer Ratings")

plt.xlabel("Discount Percentage")
plt.ylabel("Customer Rating")

plt.tight_layout()

plt.savefig(
    "reports/charts/discount_vs_rating_scatter.png",
    dpi=300
)

plt.show()


# ============================================================
# ANALYSIS 5: OVER-DISCOUNTED PRODUCT IDENTIFICATION
# ============================================================

print("\n5. OVER-DISCOUNTED PRODUCT ANALYSIS")

# Calculate category-wise median demand

category_median_demand = df_demand.groupby(
    "main_category"
)["no_of_ratings"].median()

# Add category median to each product

df_demand["category_median_demand"] = (
    df_demand["main_category"]
    .map(category_median_demand)
)

# Identify over-discounted products

over_discounted = df_demand[
    (df_demand["discount_percentage"] > 60) &
    (df_demand["no_of_ratings"] < df_demand["category_median_demand"]) &
    (df_demand["ratings"] < 4.0)
].copy()

# Select important columns

over_discounted = over_discounted[
    [
        "name",
        "main_category",
        "sub_category",
        "actual_price",
        "discount_price",
        "discount_percentage",
        "ratings",
        "no_of_ratings"
    ]
]

over_discounted = over_discounted.sort_values(
    by="discount_percentage",
    ascending=False
)

print("\nOVER-DISCOUNTED PRODUCTS")
print("Total Products:", len(over_discounted))

print(
    over_discounted.head(20).to_string(index=False)
)

over_discounted.to_csv(
    "reports/tables/over_discounted_products.csv",
    index=False
)


# ============================================================
# FINAL EDA SUMMARY
# ============================================================

print("\n" + "=" * 65)
print("EXPLORATORY DATA ANALYSIS COMPLETED")
print("=" * 65)

print("Total Products:", len(df))

print(
    "Average Discount:",
    round(df["discount_percentage"].mean(), 2),
    "%"
)

print(
    "Median Discount:",
    round(df["discount_percentage"].median(), 2),
    "%"
)

print(
    "Average Rating:",
    round(df_demand["ratings"].mean(), 2)
)

print(
    "Over-Discounted Products:",
    len(over_discounted)
)

print("\nCharts saved in: reports/charts")

print("Analysis tables saved in: reports/tables")

print("\nEDA COMPLETED SUCCESSFULLY!")
