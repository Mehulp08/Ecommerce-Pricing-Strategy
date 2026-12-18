# 1. Import required libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Load dataset
df = pd.read_csv(
    "amazon-products.csv",
    low_memory=False
)

# 3. Display first five rows
print(df.head())

# 4. Dataset shape
print(df.shape)

# 5. Column names
print(df.columns)

# 6. Data types
print(df.dtypes)

# 7. Missing values
print(df.isnull().sum())

# 8. Duplicate records
print(df.duplicated().sum())

# 9. Statistical summary
print(df.describe(include="all"))

# 10. Unique categories
print(df["main_category"].nunique())