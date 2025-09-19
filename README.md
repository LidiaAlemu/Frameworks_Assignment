# CORD-19 Research Data Analysis

## 📋 Project Overview
This project analyzes metadata from the CORD-19 dataset, containing information about COVID-19 research papers. The analysis includes data cleaning, visualization, and an interactive web application.

## 🎯 Learning Objectives Achieved
- ✅ Practice loading and exploring a real-world dataset
- ✅ Learn basic data cleaning techniques  
- ✅ Create meaningful visualizations
- ✅ Build a simple interactive web application
- ✅ Present data insights effectively

## 📊 Dataset Information
- **Source**: CORD-19 metadata.csv from Kaggle
- **Original size**: 1.5+ GB, ~1 million rows
- **Sample used**: 51,907 rows (10% random sample)
- **Time period**: 1878-2023 (focus on 2020-2023 for COVID research)

## 🛠️ Technical Implementation

### Files Structure

cord19-analysis/
├── clean_data.py # Data cleaning and preparation
├── analyze_data.py # Data analysis and visualization
├── app.py # Streamlit web application
├── cleaned_metadata_sample.csv # Processed data sample
├── *.png # Generated visualizations
├── .gitignore # Git configuration
└── README.md # This documentation



### Key Steps Completed

1. **Data Loading & Exploration**: Loaded metadata, examined structure, identified missing values
2. **Data Cleaning**: 
   - Removed rows with missing titles/publication dates
   - Handled inconsistent data types
   - Extracted publication year from dates
   - Added abstract word count feature
3. **Data Analysis**:
   - Publication trends over time
   - Top journals by paper count
   - Word frequency analysis in titles
   - Abstract length distribution
4. **Visualization**: Created multiple charts showing key insights
5. **Web Application**: Built interactive Streamlit dashboard with filters

## 📈 Key Findings

### Publications Over Time
- COVID-19 research exploded in 2020, with thousands of papers published
- Research output remained high through 2021-2023
- Significant increase compared to pre-2020 levels

### Top Journals
- Multiple medical and scientific journals published COVID research
- High concentration of papers in top-tier journals
- Diverse range of publications covering the topic

### Title Analysis
- Common themes: "health", "patients", "clinical", "infection", "care"
- Reflects medical and public health focus of COVID research
- Technical terms like "assay", "antibody", "vaccine" appear frequently

## 🚀 How to Run the Project

1. **Install requirements**:
   ```bash
   pip install pandas matplotlib seaborn streamlit wordcloud

2. **Run data processing**:
    ```bash
    python clean_data.py

3. **Run analysis**:
    ```bash
    python analyze_data.py

4. **Launch web app**:
    ```bash
    streamlit run app.py