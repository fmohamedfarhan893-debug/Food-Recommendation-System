import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("cleaned_food_dataset.csv")

print("First 5 Rows:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe())

# Calories Distribution
plt.figure(figsize=(6,4))
plt.hist(df["Calories"], bins=8)
plt.title("Calories Distribution")
plt.xlabel("Calories")
plt.ylabel("Count")
plt.show()

# Goal Count
plt.figure(figsize=(6,4))
df["Goal"].value_counts().plot(kind="bar")
plt.title("Food Goals")
plt.xlabel("Goal")
plt.ylabel("Number of Foods")
plt.show()