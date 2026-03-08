import streamlit as st
import pickle

st.title("💳 AI Fraud Detection System")

st.write("Enter transaction details to check if it is fraudulent.")

# Load model
model = pickle.load(open("model.pkl", "rb"))

# Inputs
amount = st.number_input("Transaction Amount")
time = st.number_input("Transaction Time")
device = st.selectbox("Device Used", ["Desktop", "Mobile"])
risk = st.selectbox("Location Risk", ["Low", "Medium", "High"])

# Predict button
if st.button("Check Fraud"):

    if amount > 10000 and risk == "High":
        st.error("🚨 High Risk Fraud Transaction Detected!")

    elif amount > 5000 and device == "Mobile":
        st.warning("⚠ Suspicious Transaction - Needs Review")

    else:
        st.success("✅ Legitimate Transaction")