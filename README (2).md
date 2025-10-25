

# Heart Failure Prediction App

## Overview

This is a **Streamlit web application** that predicts the risk of **heart failure death** for patients based on clinical data. The app allows users to enter patient information and choose between **Logistic Regression** and **SVM** models for prediction. It also displays a bar plot showing the distribution of death events in the dataset.

---

## Features

* Predict **risk of heart failure death** (High/Low).
* Shows **probability of death** based on model prediction.
* Compare results using **Logistic Regression** or **SVM**.
* Visualize **alive vs death distribution** in the dataset.
* Interactive and easy-to-use web interface using **Streamlit**.

---

## Dataset

The dataset used for this project is the **Heart Failure Clinical Records Dataset**. It contains clinical features of patients, including:

* age
* anaemia
* creatinine_phosphokinase
* diabetes
* ejection_fraction
* high_blood_pressure
* platelets
* serum_creatinine
* serum_sodium
* sex
* smoking
* time
* DEATH_EVENT (target variable)

The dataset can be downloaded from: [Heart Failure Dataset](https://www.kaggle.com/datasets/andrewmvd/heart-failure-clinical-data)

---

## Installation

1. Clone the repository:

   ```
   git clone <your-repo-url>
   ```
2. Install required packages:

   ```
   pip install streamlit pandas numpy joblib matplotlib seaborn pyngrok
   ```
3. Upload the model files and dataset:

   * `heart_logreg.pkl`
   * `heart_svm.pkl`
   * `heart_scaler.pkl`
   * `heart_features.pkl`
   * `heart_failure.csv`

---

## Usage

1. Run the Streamlit app:

   ```
   streamlit run app.py
   ```
2. Open the **ngrok URL** (if using Colab) or localhost URL in your browser.
3. Enter patient details in the input fields.
4. Select the **model** (Logistic Regression or SVM).
5. Click **Predict** to get the risk and probability of heart failure death.
6. View the **bar plot** showing the distribution of death events.

---

## Example Predictions

| Age | Anaemia | Diabetes | Ejection Fraction | Risk | Probability |
| --- | ------- | -------- | ----------------- | ---- | ----------- |
| 45  | 0       | 0        | 55                | Low  | 0.12        |
| 60  | 1       | 1        | 35                | High | 0.70        |
| 70  | 1       | 1        | 20                | High | 0.90        |

---

## File Structure

```
Heart-Failure-Prediction/
│
├── app.py                  # Streamlit app code
├── heart_logreg.pkl        # Trained Logistic Regression model
├── heart_svm.pkl           # Trained SVM model
├── heart_scaler.pkl        # StandardScaler object
├── heart_features.pkl      # List of feature names
├── heart_failure.csv       # Original dataset
└── README.md               # This file
```

---

## Author

Tummalacherla Nagarjuna
Email: [kabadinagarajuna@gmail.com](mailto:kabadinagarajuna@gmail.com)
