#Part 1: Data Loading and Basic Exploration

#1.Download and Load the Data

# Import required libraries
import pandas as pd

# Load the metadata.csv file
df = pd.read_csv('metadata.csv')

# Display the first few rows
print("First 5 rows of the dataset:")
print(df.head())

# Display DataFrame structure
print("\nDataFrame Info:")
print(df.info())

#2.Basic Data Exploration

# Check DataFrame dimensions
print("\nDataFrame Dimensions (rows, columns):")
print(df.shape)

# Check data types
print("\nData Types:")
print(df.dtypes)

# Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Basic statistics for numerical columns
print("\nBasic Statistics:")
print(df.describe())	



#Part 2: Data Cleaning and Preparation
#3.Handle Missing Data


# Identify columns with high missing values
missing_percentage = df.isnull().mean() * 100
print("\nPercentage of Missing Values per Column:")
print(missing_percentage)

# Drop columns with more than 50% missing values (if any)
df_cleaned = df.loc[:, missing_percentage < 50]

# Fill missing values in 'abstract' with 'No Abstract' and 'title' with 'No Title'
df_cleaned['abstract'] = df_cleaned['abstract'].fillna('No Abstract')
df_cleaned['title'] = df_cleaned['title'].fillna('No Title')

# Verify missing values after cleaning
print("\nMissing Values After Cleaning:")
print(df_cleaned.isnull().sum())


#4.Prepare Data for Analysis


# Convert 'publish_time' to datetime
df_cleaned['publish_time'] = pd.to_datetime(df_cleaned['publish_time'], errors='coerce')

# Extract year from publication date
df_cleaned['year'] = df_cleaned['publish_time'].dt.year

# Create a column for abstract word count
df_cleaned['abstract_word_count'] = df_cleaned['abstract'].apply(lambda x: len(str(x).split()))

# Display updated DataFrame
print("\nUpdated DataFrame with New Columns:")
print(df_cleaned[['title', 'year', 'abstract_word_count']].head())


#Part 3: Data Analysis and Visualization
#5.Basic Analysis

# Count papers by publication year
year_counts = df_cleaned['year'].value_counts().sort_index()
print("\nPapers by Publication Year:")
print(year_counts)

# Identify top 5 journals
top_journals = df_cleaned['journal'].value_counts().head(5)
print("\nTop 5 Journals:")
print(top_journals)

# Simple word frequency in titles
from collections import Counter
words = ' '.join(df_cleaned['title'].dropna()).lower().split()
word_freq = Counter(words).most_common(10)
print("\nTop 10 Words in Titles:")
print(word_freq)

#6.Visualizations
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Plot number of publications by year
plt.figure(figsize=(10, 6))
sns.barplot(x=year_counts.index, y=year_counts.values)
plt.title('Number of Publications by Year')
plt.xlabel('Year')
plt.ylabel('Number of Papers')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('publications_by_year.png')
plt.show()

# Bar chart of top 5 journals
plt.figure(figsize=(10, 6))
sns.barplot(x=top_journals.values, y=top_journals.index)
plt.title('Top 5 Journals Publishing COVID-19 Research')
plt.xlabel('Number of Papers')
plt.ylabel('Journal')
plt.tight_layout()
plt.savefig('top_journals.png')
plt.show()

# Word cloud of paper titles
text = ' '.join(df_cleaned['title'].dropna())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
plt.figure(figsize=(10, 6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Word Cloud of Paper Titles')
plt.tight_layout()
plt.savefig('wordcloud_titles.png')
plt.show()

# Distribution of paper counts by source
source_counts = df_cleaned['source_x'].value_counts().head(10)
plt.figure(figsize=(10, 6))
sns.barplot(x=source_counts.values, y=source_counts.index)
plt.title('Distribution of Papers by Source')
plt.xlabel('Number of Papers')
plt.ylabel('Source')
plt.tight_layout()
plt.savefig('source_distribution.png')
plt.show()


#Part 4: Streamlit Application
#7.Create a Streamlit App
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Set page title and description
st.title("CORD-19 Data Explorer")
st.write("A simple web app to explore COVID-19 research papers from the CORD-19 dataset.")

# Load data
df = pd.read_csv('metadata.csv')
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Interactive widget: Year range slider
year_range = st.slider("Select Year Range", int(df['year'].min()), int(df['year'].max()),
                       (2020, 2021))

# Filter data by selected year range
filtered_df = df[df['year'].between(year_range[0], year_range[1])]

# Display sample of the data
st.subheader("Sample of Filtered Data")
st.write(filtered_df[['title', 'journal', 'publish_time']].head())

# Display visualizations
st.subheader("Visualizations")

# Publications by year
st.image('publications_by_year.png', caption='Number of Publications by Year')

# Top journals
st.image('top_journals.png', caption='Top 5 Journals')

# Word cloud
st.image('wordcloud_titles.png', caption='Word Cloud of Paper Titles')

# Source distribution
st.image('source_distribution.png', caption='Distribution of Papers by Source')

# Display basic statistics
st.subheader("Basic Statistics")
st.write(f"Total papers in selected year range: {len(filtered_df)}")
st.write(f"Top journal in selection: {filtered_df['journal'].value_counts().idxmax()}")



