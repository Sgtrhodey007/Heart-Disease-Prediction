# dashboard/app.py

import streamlit as st
import joblib
import numpy as np

streamlit run 

model = joblib.load("C:/Users/tanma/Downloads/HealthRiskPredictionProject/models/data_split.pkl")

st.title("🩺 Health Risk Prediction")

age = st.slider("Age", 30, 80)
chol = st.slider("Cholesterol", 100, 400)
glucose = st.slider("Glucose", 70, 200)
bmi = st.slider("BMI", 15.0, 45.0)
heart_rate = st.slider("Heart Rate", 50, 150)

features = np.array([[age, chol, glucose, bmi, heart_rate]])

if st.button("Predict"):
    result = model.predict(features)
    if result[0] == 1:
        st.error("⚠️ High Risk Detected")
    else:
        st.success("✅ Low Risk")
