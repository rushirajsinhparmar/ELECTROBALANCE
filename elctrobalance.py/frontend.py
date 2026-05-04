import streamlit as st
import joblib
import numpy as np

# Load model & scaler
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

# ---------- FUNCTIONS ----------

def predict_bill(input_data):
    input_array = np.array(input_data).reshape(1, -1)
    input_scaled = scaler.transform(input_array)
    return model.predict(input_scaled)[0]


def budget_analysis(income, bill):
    percent = (bill / income) * 100 if income > 0 else 0

    if percent < 5:
        status = "Good ✅"
    elif percent < 10:
        status = "Moderate ⚠️"
    else:
        status = "High 🚨"

    return percent, status


def suggestions(ac_hours, bill):
    tips = []

    if ac_hours > 6:
        tips.append("Reduce AC usage by 1-2 hours to save electricity")

    if bill > 3000:
        tips.append("Use fan instead of AC at night")

    if not tips:
        tips.append("Your usage looks efficient 👍")

    return tips


# ---------- UI ----------

st.title("⚡ ELECTROBALANCE: Your Electricity Bill Predictor")

income = st.number_input("Monthly Income (₹)", min_value=0)
ac = st.slider("AC hours/day", 0, 12)
fan = st.slider("Fan hours/day", 0, 24)

# Add remaining features (IMPORTANT)
tv = st.slider("TV hours/day", 0, 10)
fridge = st.selectbox("Fridge Usage", [0, 1])
wm = st.slider("Washing Machine uses/week", 0, 7)
lights = st.slider("Lights hours/day", 0, 12)
house = st.selectbox("House Size", [1, 2, 3])
temp = st.slider("Temperature (°C)", 20, 45)


# ---------- PREDICTION ----------

if st.button("Predict"):

    input_data = [income, ac, fan, tv, fridge, wm, lights, house, temp]

    bill = predict_bill(input_data)
    percent, status = budget_analysis(income, bill)
    tips = suggestions(ac, bill)

    st.subheader("💰 Results")

    st.write(f"Predicted Bill: ₹{bill:.2f}")
    st.write(f"Electricity Usage: {percent:.2f}% ({status})")

    st.subheader("📉 Suggestions")
    for tip in tips:
        st.write(f"✔ {tip}")