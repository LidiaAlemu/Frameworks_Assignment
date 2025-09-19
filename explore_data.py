# explore_data.py
# This script is for Part 1: Data Loading and Basic Exploration

import pandas as pd

# 1. Load the dataset
print("STEP 1: Loading the data...")
df = pd.read_csv('metadata.csv')
print("Data loaded successfully!\n")

# 2. Let's see what we're working with
print("STEP 2: First look at the data")
print("The first 5 rows of the dataset:")
print(df.head())
print("\n") # This just adds an empty line for readability

# 3. Check the size of the dataset
print("STEP 3: Checking the dimensions")
print(f"The dataset has {df.shape[0]} rows and {df.shape[1]} columns.")
print("\n")

# 4. Check the data types
print("STEP 4: Checking data types")
print(df.dtypes)
print("\n")

# 5. Check for missing values
print("STEP 5: Looking for missing values")
missing_values = df.isnull().sum()
print("Number of missing values per column:")
print(missing_values)
print("\n")

# 6. A better view of missing data (percentage)
print("STEP 6: Percentage of missing values")
missing_percentage = (df.isnull().sum() / len(df)) * 100
print(missing_percentage)
print("\n")

# 7. Basic statistics for numerical columns
print("STEP 7: Basic statistics for numerical columns")
print(df.describe())
print("\n")

print("PART 1 COMPLETE! Please review the output above.")