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
#1.Handle Missing Data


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


#2.Prepare Data for Analysis


# Convert 'publish_time' to datetime
df_cleaned['publish_time'] = pd.to_datetime(df_cleaned['publish_time'], errors='coerce')

# Extract year from publication date
df_cleaned['year'] = df_cleaned['publish_time'].dt.year

# Create a column for abstract word count
df_cleaned['abstract_word_count'] = df_cleaned['abstract'].apply(lambda x: len(str(x).split()))

# Display updated DataFrame
print("\nUpdated DataFrame with New Columns:")
print(df_cleaned[['title', 'year', 'abstract_word_count']].head())
