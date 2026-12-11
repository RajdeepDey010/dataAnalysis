import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load the Titanic dataset
df = pd.read_csv('titanic.csv')

# displaying records post loading the dataset
print("Dataset Shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

print("\nData types and non-null counts:")
print(df.info())

print("\nBasic statistics:")
print(df.describe())

# removing duplicate values in columns
print("Total rows:", len(df))
print("Duplicate rows:", df.duplicated().sum())

print("Duplicate PassengerId:", df['PassengerId'].duplicated().sum())

df = df.drop_duplicates()
print("After removing duplicates:", len(df))

# These columns won't help with prediction or are too sparse
print("Columns before dropping:", df.shape)
df = df.drop(columns=['PassengerId', 'Name', 'Ticket', 'Cabin'])
print("Columns after dropping irrelevant ones:", df.shape)
print("Remaining columns:", df.columns.tolist())