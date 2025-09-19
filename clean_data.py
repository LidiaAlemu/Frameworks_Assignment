# clean_data.py
# This script is for Part 2: Data Cleaning and Preparation (SAMPLE VERSION)

import pandas as pd
import os

print("WORKING WITH 10% SAMPLE DUE TO STORAGE LIMITATIONS")
print("DEBUG: Current working directory:", os.getcwd())

# ----------------------------------------------------------------------------
# STEP 1: Load only a 10% sample of the data
# ----------------------------------------------------------------------------
print("STEP 1: Loading 10% sample of the data...")

# Define columns we need
columns_to_use = ['cord_uid', 'title', 'abstract', 'publish_time', 'authors', 'journal', 'doi']

# Read a 10% random sample
df = pd.read_csv('metadata.csv', usecols=columns_to_use)
df = df.sample(frac=0.1, random_state=42)  # 10% sample for consistency
print(f"Sample size: {df.shape[0]} rows, {df.shape[1]} columns\n")

# ----------------------------------------------------------------------------
# STEP 2: Clean the sample data
# ----------------------------------------------------------------------------
print("STEP 2: Cleaning the sample data...")
# Drop rows with missing title or publish_time
initial_count = df.shape[0]
df = df.dropna(subset=['title', 'publish_time'])
print(f"Removed {initial_count - df.shape[0]} rows with missing title/publish_time")

# Convert publish_time to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df = df.dropna(subset=['publish_time'])

# Create new columns
df['publication_year'] = df['publish_time'].dt.year
df['abstract_word_count'] = df['abstract'].apply(lambda x: len(str(x).split()) if pd.notna(x) else 0)

print(f"Final sample size: {df.shape[0]} rows")
print(f"Year range: {int(df['publication_year'].min())} to {int(df['publication_year'].max())}\n")

# ----------------------------------------------------------------------------
# STEP 3: Save the cleaned sample
# ----------------------------------------------------------------------------
print("STEP 3: Saving cleaned sample data...")
output_filename = 'cleaned_metadata_sample.csv'

try:
    df.to_csv(output_filename, index=False)
    file_size = os.path.getsize(output_filename)
    print(f"SUCCESS: Saved {df.shape[0]} rows to '{output_filename}'")
    print(f"File size: {file_size} bytes")
    
except Exception as e:
    print(f"ERROR: Could not save file: {e}")
    print("Showing preview of cleaned data instead:")
    print(df.head())
    print(df.info())

print("\nPART 2 COMPLETE! Sample data cleaning finished.")
print("Ready for analysis and visualization in Part 3.")