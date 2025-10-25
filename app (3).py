import streamlit as st
import pandas as pd
import numpy as np
import joblib

logreg_model = joblib.load('heart_logreg.pkl')
svm_model = joblib.load('heart_svm.pkl')
scaler = joblib.load('heart_scaler.pkl')
features = joblib.load('heart_features.pkl')

st.set_page_config(page_title='Heart Failure Prediction', layout = 'centered')
st.title('Heart Failure Predicition')

st.write("Enter patient details to predict risk of death:")

input_data ={}
for feature in features:
  value = st.number_input(f"Enter {feature}",value = 0.0)
  input_data[feature] = value

user_input = pd.DataFrame([input_data])
user_scaled = scaler.transform(user_input)

model_choice = st.selectbox("Select Model", ["Logistic Regression", "SVM"])

if st.button("predict"):
  if model_choice == "Logistic Regression":
    pred = logreg_model.predict(user_scaled)[0]
    prob = logreg_model.predict_proba(user_scaled)[0][1]
  else:
    # SVM does not have predict_proba by default, need probability=True
    # if SVC was initialized with probability=True
    # For simplicity, let's just use the prediction for SVM here
    pred = svm_model.predict(user_scaled)[0]
    # If you want probability for SVM, initialize SVC with probability=True
    # For now, just show prediction for SVM
    prob = "N/A (Probability not available for SVM without probability=True)"


  result = "High Risk of Heart Failure Death" if pred == 1 else "Low Risk of Heart Failure Death"
  st.subheader(f"Prediction: {result}")
  if prob != "N/A (Probability not available for SVM without probability=True)":
      st.write(f"Probability: {prob:.2f}")
  else:
      st.write(f"Probability: {prob}")
