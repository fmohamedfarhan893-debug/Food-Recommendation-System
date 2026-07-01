import pandas as pd

# Load dataset
df = pd.read_csv("cleaned_food_dataset.csv")

print("🍎 Smart Food Recommendation System")

goal = input("Enter your Goal (Weight Loss / Weight Gain / Maintain): ")

# Filter foods based on goal
recommendations = df[df["Goal"].str.lower() == goal.lower()]

if recommendations.empty:
    print("\n❌ No recommendations found!")
else:
    print(f"\n✅ Recommended Foods for {goal}:")
    print(recommendations[["Food", "Calories", "Protein", "Carbs", "Fat"]].to_string(index=False))