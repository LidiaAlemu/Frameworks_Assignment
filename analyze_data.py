# analyze_data.py
# This script is for Part 3: Data Analysis and Visualization

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import re
from collections import Counter

# Set up visualization style
plt.style.use('default')
sns.set_palette("husl")
print("STEP 1: Loading cleaned data...")

# Load the cleaned sample data
try:
    df = pd.read_csv('cleaned_metadata_sample.csv')
    print(f"Successfully loaded {df.shape[0]} rows and {df.shape[1]} columns")
except:
    print("Error: Could not find cleaned_metadata_sample.csv")
    print("Please run clean_data.py first to create the cleaned data file.")
    exit()

# ----------------------------------------------------------------------------
# ANALYSIS 1: Publications over time
# ----------------------------------------------------------------------------
print("\nANALYSIS 1: Publications over time")

# Count papers by year
yearly_counts = df['publication_year'].value_counts().sort_index()

# Filter for recent years (2000 onwards for better visualization)
yearly_counts_recent = yearly_counts[yearly_counts.index >= 2000]

plt.figure(figsize=(12, 6))
plt.bar(yearly_counts_recent.index, yearly_counts_recent.values)
plt.title('Number of COVID-19 Research Papers by Year (2000-2024)')
plt.xlabel('Publication Year')
plt.ylabel('Number of Papers')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('publications_by_year.png')
plt.close()
print("Saved chart: publications_by_year.png")

# ----------------------------------------------------------------------------
# ANALYSIS 2: Top journals
# ----------------------------------------------------------------------------
print("\nANALYSIS 2: Top publishing journals")

# Get top 10 journals by paper count
top_journals = df['journal'].value_counts().head(10)

plt.figure(figsize=(12, 6))
top_journals.plot(kind='barh')
plt.title('Top 10 Journals by Number of COVID-19 Papers')
plt.xlabel('Number of Papers')
plt.ylabel('Journal Name')
plt.gca().invert_yaxis()  # Display highest count at top
plt.tight_layout()
plt.savefig('top_journals.png')
plt.close()
print("Saved chart: top_journals.png")

# ----------------------------------------------------------------------------
# ANALYSIS 3: Word frequency in titles
# ----------------------------------------------------------------------------
print("\nANALYSIS 3: Word frequency in paper titles")

# Combine all titles into one text
all_titles = ' '.join(df['title'].dropna().astype(str))

# Clean the text: remove special characters and convert to lowercase
words = re.findall(r'\b[a-zA-Z]{4,}\b', all_titles.lower())  # Get words with 4+ letters
word_freq = Counter(words)

# Get top 20 most common words (excluding common stop words)
stop_words = {'study', 'research', 'using', 'based', 'analysis', 'results', 'method', 'model', 'data', 'effect'}
top_words = {word: count for word, count in word_freq.items() 
             if word not in stop_words and count > 50}
top_words = dict(sorted(top_words.items(), key=lambda x: x[1], reverse=True)[:15])

plt.figure(figsize=(12, 6))
plt.barh(list(top_words.keys()), list(top_words.values()))
plt.title('Most Frequent Words in Paper Titles (excluding common words)')
plt.xlabel('Frequency')
plt.ylabel('Words')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig('title_word_frequency.png')
plt.close()
print("Saved chart: title_word_frequency.png")

# ----------------------------------------------------------------------------
# ANALYSIS 4: Abstract length distribution
# ----------------------------------------------------------------------------
print("\nANALYSIS 4: Abstract length distribution")

plt.figure(figsize=(12, 6))
plt.hist(df['abstract_word_count'], bins=50, edgecolor='black', alpha=0.7)
plt.title('Distribution of Abstract Word Counts')
plt.xlabel('Word Count')
plt.ylabel('Number of Papers')
plt.axvline(df['abstract_word_count'].mean(), color='red', linestyle='--', 
            label=f'Mean: {df["abstract_word_count"].mean():.1f} words')
plt.legend()
plt.tight_layout()
plt.savefig('abstract_length_distribution.png')
plt.close()
print("Saved chart: abstract_length_distribution.png")

# ----------------------------------------------------------------------------
# SUMMARY STATISTICS
# ----------------------------------------------------------------------------
print("\nSUMMARY STATISTICS:")
print(f"Total papers in sample: {len(df):,}")
print(f"Time period: {df['publication_year'].min()} - {df['publication_year'].max()}")
print(f"Average abstract length: {df['abstract_word_count'].mean():.1f} words")
print(f"Number of unique journals: {df['journal'].nunique()}")

print("\nPART 3 COMPLETE! All analyses finished and visualizations saved.")
print("Generated charts:")
print("- publications_by_year.png")
print("- top_journals.png") 
print("- title_word_frequency.png")
print("- abstract_length_distribution.png")