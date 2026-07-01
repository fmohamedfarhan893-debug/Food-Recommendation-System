import streamlit as st
import pandas as pd

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="Smart Food Recommendation System",
    page_icon="🍎",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
food_data = pd.read_csv("cleaned_food_dataset.csv")

# ---------------- CSS ----------------
st.markdown("""
<style>

.stApp{
    background: linear-gradient(to right,#E8F5E9,#FFFFFF);
}

.main-title{
    text-align:center;
    font-size:45px;
    color:#2E7D32;
    font-weight:bold;
}

.sub-title{
    text-align:center;
    color:gray;
    font-size:18px;
}

div.stButton > button{
    background:#2E7D32;
    color:white;
    border-radius:12px;
    height:55px;
    width:100%;
    font-size:18px;
    font-weight:bold;
    border:none;
}

div.stButton > button:hover{
    background:#1B5E20;
    color:white;
}

[data-testid="stMetric"]{
    background:white;
    padding:15px;
    border-radius:12px;
    box-shadow:0px 3px 10px rgba(0,0,0,0.2);
}

div[data-testid="stDataFrame"]{
    background:white;
    padding:10px;
    border-radius:10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🍏 Smart Food App")

st.sidebar.success("Healthy Lifestyle Tips")

st.sidebar.write("""
🥗 Eat Healthy

💧 Drink 2.5 - 3 Litres Water

🏃 Exercise Daily

😴 Sleep 7-8 Hours

❤️ Stay Happy
""")

# ---------------- TITLE ----------------
st.markdown(
"<h1 class='main-title'>🍎 Smart Food Recommendation System</h1>",
unsafe_allow_html=True
)

st.markdown(
"<p class='sub-title'>Healthy Food Recommendation using Machine Learning</p>",
unsafe_allow_html=True
)

st.divider()

# ---------------- USER INPUT ----------------

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("👤 Enter Your Name")
    age = st.number_input("🎂 Age", 1, 100)

with col2:
    height = st.number_input("📏 Height (cm)", 50.0)
    weight = st.number_input("⚖ Weight (kg)", 10.0)

goal = st.selectbox(
    "🎯 Select Your Goal",
    ["Weight Loss", "Weight Gain", "Maintain"]
)

# ---------------- BUTTON ----------------

if st.button("🍽️ Get Recommendation"):

    bmi = weight / ((height/100)**2)

    st.success(f"Welcome {name}! 👋")

    st.metric("📊 Your BMI", round(bmi,2))

    if bmi < 18.5:
        st.info("Category : Underweight")

    elif bmi < 25:
        st.success("Category : Normal Weight")

    elif bmi < 30:
        st.warning("Category : Overweight")

    else:
        st.error("Category : Obese")

    st.divider()

    st.subheader("🥗 Daily Diet Plan")

    if goal == "Weight Loss":

        st.write("🍳 **Breakfast :** Oats, Apple, Green Tea")
        st.write("🍛 **Lunch :** Brown Rice, Grilled Chicken, Salad")
        st.write("🌙 **Dinner :** Soup, Chapati")
        st.write("💧 **Water Intake :** 3 Litres")

    elif goal == "Weight Gain":

        st.write("🍳 **Breakfast :** Idli, Egg, Milk")
        st.write("🍛 **Lunch :** Rice, Chicken, Banana")
        st.write("🌙 **Dinner :** Chapati, Paneer, Curd")
        st.write("💧 **Water Intake :** 3 Litres")

    else:

        st.write("🍳 **Breakfast :** Idli, Sambar")
        st.write("🍛 **Lunch :** Rice, Dal, Vegetables")
        st.write("🌙 **Dinner :** Chapati, Curd")
        st.write("💧 **Water Intake :** 2.5 Litres")

    st.divider()

    st.subheader("🍎 Recommended Foods")

    recommended = food_data[food_data["Goal"] == goal]

    st.dataframe(recommended, use_container_width=True)

    st.subheader("📊 Calories Chart")

    st.bar_chart(
        recommended.set_index("Food")["Calories"]
    )

    st.divider()

    st.success("✅ Stay Healthy • Eat Healthy • Live Happy ❤️")

st.divider()

st.caption("© 2026 Smart Food Recommendation System | Developed by Farhan")