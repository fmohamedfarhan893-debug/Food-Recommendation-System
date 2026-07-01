import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Smart Food Recommendation System",
    page_icon="🍎",
    layout="centered"
)

# -----------------------------
# Title
# -----------------------------
st.title("🍎 Smart Food Recommendation System")
st.markdown("### 🥗 Eat Healthy, Stay Healthy!")
st.write("Fill your details below to get your BMI and food recommendation.")

st.divider()

# -----------------------------
# User Input
# -----------------------------
name = st.text_input("👤 Enter Your Name")

age = st.number_input(
    "🎂 Enter Your Age",
    min_value=1,
    max_value=100,
    step=1
)

height = st.number_input(
    "📏 Enter Your Height (cm)",
    min_value=50.0,
    step=0.1
)

weight = st.number_input(
    "⚖️ Enter Your Weight (kg)",
    min_value=10.0,
    step=0.1
)

goal = st.selectbox(
    "🎯 Select Your Goal",
    ["Weight Loss", "Weight Gain", "Maintain"]
)

# -----------------------------
# Button
# -----------------------------
if st.button("🍎 Get Recommendation"):

    bmi = weight / ((height / 100) ** 2)

    if bmi < 18.5:
        category = "Underweight 🟡"
    elif bmi < 25:
        category = "Normal Weight 🟢"
    elif bmi < 30:
        category = "Overweight 🟠"
    else:
        category = "Obese 🔴"

    st.success("Details Submitted Successfully!")

    st.subheader("📋 Your Details")
    st.write(f"👤 Name : {name}")
    st.write(f"🎂 Age : {age}")
    st.write(f"📏 Height : {height} cm")
    st.write(f"⚖️ Weight : {weight} kg")
    st.write(f"🎯 Goal : {goal}")

    st.divider()

    st.subheader("📊 BMI Report")
    st.metric("BMI", f"{bmi:.2f}")
    st.write(f"Category : **{category}**")

    st.divider()

    st.subheader("🍽️ Recommended Foods")

    food_data = pd.read_csv("food_dataset.csv")

    recommended = food_data[
        food_data["Goal"].str.lower() == goal.lower()
    ]

    if not recommended.empty:

        st.dataframe(recommended)

        st.metric(
            "🔥 Total Calories",
            f"{recommended['Calories'].sum()} kcal"
        )

        st.metric(
            "💪 Average Protein",
            f"{recommended['Protein'].mean():.2f} g"
        )
        st.divider()

    st.subheader("📊 Calories Chart")

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.bar(
        recommended["Food"],
        recommended["Calories"]
    )

    ax.set_xlabel("Foods")
    ax.set_ylabel("Calories")
    ax.set_title("Calories of Recommended Foods")

    plt.xticks(rotation=45)

    st.pyplot(fig)

else:
    st.warning("No food found for this goal.")