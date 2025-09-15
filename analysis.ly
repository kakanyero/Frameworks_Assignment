#Part 1: Data Loading and Basic Exploration

1.Download and Load the Data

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

2.Basic Data Exploration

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
