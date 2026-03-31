import streamlit as st
import pickle
import pandas as pd

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("Smart Study Planner")
st.write("Enter your study details to predict your productivity")

# Input fields
hours = st.number_input("Hours Studied", min_value=0, max_value=24, value=4)
sleep = st.number_input("Sleep Hours", min_value=0, max_value=24, value=7)
distractions = st.number_input("Distractions (0 = none)", min_value=0, max_value=20, value=2)

# Prediction button
if st.button("Predict"):
    input_data = pd.DataFrame({
        "hours_study": [hours],
        "sleep_hours": [sleep],
        "distractions": [distractions]
    })
    
    result = model.predict(input_data)
    st.success(f"Predicted Productivity: {result[0]:.2f}")