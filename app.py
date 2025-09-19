# app.py
# This script is for Part 4: Streamlit Application

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set up the page
st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")
st.title("📊 CORD-19 Research Data Explorer")
st.write("Interactive exploration of COVID-19 research papers metadata")

# Load the data
@st.cache_data  # This caches the data for better performance
def load_data():
    return pd.read_csv('cleaned_metadata_sample.csv')

df = load_data()

# Convert publication_year to integer for filtering
df['publication_year'] = df['publication_year'].astype(int)

# Sidebar for filters
st.sidebar.header("🔍 Filters")

# Year range filter
min_year = int(df['publication_year'].min())
max_year = int(df['publication_year'].max())
year_range = st.sidebar.slider(
    "Select Publication Year Range:",
    min_value=min_year,
    max_value=max_year,
    value=(2020, max_year)
)

# Filter data based on selections
filtered_df = df[(df['publication_year'] >= year_range[0]) & 
                 (df['publication_year'] <= year_range[1])]

# Main content
col1, col2 = st.columns(2)

with col1:
    st.subheader("📈 Overview")
    st.metric("Total Papers", f"{len(filtered_df):,}")
    st.metric("Time Period", f"{year_range[0]} - {year_range[1]}")
    st.metric("Average Abstract Length", f"{filtered_df['abstract_word_count'].mean():.1f} words")

with col2:
    st.subheader("🎯 Quick Insights")
    st.write(f"• Papers from {year_range[0]}-{year_range[1]}: {len(filtered_df):,}")
    st.write(f"• Unique journals: {filtered_df['journal'].nunique()}")
    st.write(f"• Years covered: {min_year} to {max_year}")

# Tab layout
tab1, tab2, tab3, tab4 = st.tabs(["Publications Over Time", "Top Journals", "Title Analysis", "Data Sample"])

with tab1:
    st.subheader("📅 Publications by Year")
    yearly_counts = filtered_df['publication_year'].value_counts().sort_index()
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(yearly_counts.index, yearly_counts.values)
    ax.set_title(f'Publications by Year ({year_range[0]}-{year_range[1]})')
    ax.set_xlabel('Year')
    ax.set_ylabel('Number of Papers')
    plt.xticks(rotation=45)
    st.pyplot(fig)

with tab2:
    st.subheader("🏆 Top Journals")
    top_n = st.slider("Number of top journals to show:", 5, 20, 10)
    top_journals = filtered_df['journal'].value_counts().head(top_n)
    
    fig, ax = plt.subplots(figsize=(10, 8))
    top_journals.plot(kind='barh', ax=ax)
    ax.set_title(f'Top {top_n} Journals by Publication Count')
    ax.set_xlabel('Number of Papers')
    ax.invert_yaxis()
    st.pyplot(fig)

with tab3:
    st.subheader("🔤 Title Word Analysis")
    
    # Simple word frequency (using the same logic from analyze_data.py)
    import re
    from collections import Counter
    
    all_titles = ' '.join(filtered_df['title'].dropna().astype(str))
    words = re.findall(r'\b[a-zA-Z]{4,}\b', all_titles.lower())
    word_freq = Counter(words)
    
    # Remove common stop words
    stop_words = {'study', 'research', 'using', 'based', 'analysis', 'results', 
                 'method', 'model', 'data', 'effect', 'covid', 'pandemic'}
    filtered_words = {word: count for word, count in word_freq.items() 
                     if word not in stop_words and count > 10}
    
    top_words = dict(sorted(filtered_words.items(), key=lambda x: x[1], reverse=True)[:15])
    
    fig, ax = plt.subplots(figsize=(10, 8))
    ax.barh(list(top_words.keys()), list(top_words.values()))
    ax.set_title('Most Frequent Words in Paper Titles')
    ax.set_xlabel('Frequency')
    st.pyplot(fig)

with tab4:
    st.subheader("📋 Data Sample")
    st.write(f"Showing 10 random papers from the filtered dataset ({len(filtered_df)} total):")
    st.dataframe(filtered_df[['title', 'journal', 'publication_year', 'abstract_word_count']].sample(10))

# Footer
st.sidebar.markdown("---")
st.sidebar.info(
    "**About:** This app analyzes metadata from the CORD-19 dataset. "
    "Data includes COVID-19 research papers from various sources."
)