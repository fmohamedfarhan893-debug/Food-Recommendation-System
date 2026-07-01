import pandas as pd

# Load dataset
df = pd.read_csv("food_dataset.csv")

print("Original Shape:", df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing numerical values with median
num_cols = df.select_dtypes(include=["int64", "float64"]).columns

for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

# Fill missing categorical values with mode
cat_cols = df.select_dtypes(include=["object", "string"]).columns

for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

print("\nCleaned Shape:", df.shape)

# Save cleaned dataset
df.to_csv("cleaned_food_dataset.csv", index=False)

print("\n✅ Cleaned dataset saved successfully!")