## Meet Trusarbhai Patel - 202407335
## Dhruvi Nilesh Thakkar - 202401915
## Jyotsna Joshy - 202404936


# Importing pandas library
import pandas as pd

# Loading the dataset for data preprocessing
df = pd.read_csv("processed_dataset.csv")
print(df.head())

# Dropping Age column for setting the target as RiskLevel
df_drop_Age = df.drop(columns=["Age"])
print(df_drop_Age.head())


# Getting output in CVS format and will be stored in the name as Age_Impact.csv
df_drop_Age.to_csv('Age_Impact.csv', index=False)