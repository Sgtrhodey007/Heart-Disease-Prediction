# Heart-Disease-Prediction
Heart Disease Prediction using Machine Learning | A predictive analytics project built with the Framingham Heart Study dataset to identify the risk of heart disease based on lifestyle and clinical factors. Includes data preprocessing, EDA, feature scaling, model building, and a Streamlit web app for real-time prediction.

# 🫀 Heart Disease Prediction using Machine Learning

This project predicts the likelihood of heart disease using the **Framingham Heart Study dataset**.  
It applies various **machine learning models** to analyze health and lifestyle factors and provides an **interactive Streamlit web app** for real-time predictions.

---

## 📊 Project Overview

Heart disease remains a leading cause of mortality worldwide.  
This project uses data-driven insights to **predict heart disease risk** based on parameters like age, cholesterol, BMI, smoking habits, blood pressure, and glucose levels.

---

## 🧠 Key Features
- 🧩 **Data Cleaning & Preprocessing**
- 📈 **Exploratory Data Analysis (EDA)** using Matplotlib & Seaborn
- ⚙️ **Feature Scaling** with StandardScaler
- 🤖 **Machine Learning Models:**
  - Logistic Regression  
  - Random Forest  
  - XGBoost  
  - Support Vector Machine (SVM)
- 📊 **Model Evaluation:** Accuracy, Precision, Recall, F1-Score, ROC-AUC
- 🌐 **Streamlit Web App** for real-time prediction

---

## 🧾 Dataset

**Source:** [Framingham Heart Study Dataset (Kaggle)](https://www.kaggle.com/datasets/aasheesh200/framingham-heart-study-dataset)

| Feature | Description |
|----------|-------------|
| age | Age of the patient |
| sex | Male/Female |
| cigsPerDay | Cigarettes smoked per day |
| BPMeds | On blood pressure medication (1 = Yes, 0 = No) |
| totChol | Total cholesterol level |
| sysBP | Systolic blood pressure |
| diaBP | Diastolic blood pressure |
| BMI | Body Mass Index |
| heartRate | Heart rate (bpm) |
| glucose | Blood glucose level |
| TenYearCHD | Target variable (1 = Heart disease risk, 0 = No risk) |

---

## 🧰 Tech Stack

| Category | Tools / Libraries |
|-----------|------------------|
| Language | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn, XGBoost |
| Web App | Streamlit |
| Environment | Jupyter Notebook / VS Code |

---

## ⚙️ How to Run the Project

### 1️⃣ Clone this repository
```bash
git clone https://github.com/yourusername/heart-disease-prediction.git
cd heart-disease-prediction
