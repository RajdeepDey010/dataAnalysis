
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#load dataset
df = pd.read_csv("stock_data.csv")
print("Dataset Shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())
print("\nData types and non-null counts:")
print(df.info())

print("\nBasic statistics:")
print(df.describe())

print("Total rows:", len(df))
print("Duplicate rows:", df.duplicated().sum())

print("Duplicate Security Name:", df['Security Name'].duplicated().sum())

# print("Columns before dropping:", df.shape)
