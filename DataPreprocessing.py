## Meet Trusarbhai Patel - 202407335
## Dhruvi Nilesh Thakkar - 202401915
## Jyotsna Joshy - 202404936


# Importing pandas library
import pandas as pd

# Importing os for constructing paths dynamically

import os

# Getting the current directory of the script
script_dir = os.path.dirname(__file__)

# Building the path to the file
csv_file_path = os.path.join(script_dir, 'Dataset Files/Maternal Health Risk Data Set.csv')

# Loading the dataset for data preprocessing
df = pd.read_csv(csv_file_path)
print(df.head())

# Checking the null values in the dataset
print(df.isnull().sum())

# Checking for duplicate values
# print(df.duplicated())

# Dropping the duplicated values from the dataset
# df_unique = df.drop_duplicates()
# print(df_unique)

# Checking for duplicates after eliminating those 
# print(df_unique.duplicated().sum())

# Getting output in CVS format and will be stored in the name as my_data.csv
df.to_csv('dataset.csv', index=False)
df.to_csv('processed_dataset.csv', index=False)