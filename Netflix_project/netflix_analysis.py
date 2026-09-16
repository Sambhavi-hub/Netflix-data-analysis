import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("netflix_full.csv")

print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nDataset information:")
df.info()

print("\nMissing values:")
print(df.isnull().sum())

print("\nNumber of duplicate rows:")
print(df.duplicated().sum())

missing_percentage = df.isnull().mean() * 100

print("\nMissing value percentage:")
print(missing_percentage)

# Fill missing creator and country values
df["creator"] = df["creator"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["genres"] = df["genres"].fillna("Unknown")

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nData types:")
print(df.dtypes)

print("\nTime values:")
print(df["time"].value_counts().head(20))

print("\nContent types:")
print(df["type"].value_counts())

# Extract numerical value from time
df["duration_value"] = df["time"].str.extract(r"(\d+)").astype(int)

# Identify duration unit
df["duration_unit"] = np.where(
    df["time"].str.contains("min"),
    "Minutes",
    "Seasons"
)

print("\nDuration data:")
print(df[["time", "duration_value", "duration_unit"]].head(10))

# Graph 1: Movies vs TV Shows

sns.countplot(data=df, x="type")

plt.title("Number of Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")

plt.show()

# Graph 2: Netflix Titles by Release Year

year_counts = df["year"].value_counts().sort_index()

sns.lineplot(
    x=year_counts.index,
    y=year_counts.values,
    marker="o"
)

plt.title("Number of Netflix Titles by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")

plt.show()