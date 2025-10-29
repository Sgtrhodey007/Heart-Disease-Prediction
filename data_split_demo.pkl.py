# Re-run after environment reset
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import joblib

# Create a demo dataset with 5 features
df = pd.DataFrame({
    'age': [55, 60, 45, 50, 39, 63],
    'totChol': [250, 240, 190, 220, 180, 260],
    'glucose': [100, 120, 85, 110, 95, 130],
    'BMI': [28.5, 32.0, 25.4, 27.1, 24.3, 33.5],
    'heartRate': [80, 76, 85, 79, 72, 88],
    'TenYearCHD': [1, 1, 0, 1, 0, 1]
})

# Drop rows with missing values if any
df = df.dropna()

# Select only 5 features for demo
X = df[['age', 'totChol', 'glucose', 'BMI', 'heartRate']]
y = df['TenYearCHD']

# Split and scale
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train logistic regression model
model = LogisticRegression()
model.fit(X_train_scaled, y_train)

# Save the demo model and scaler
demo_model_path = "C:/Users/tanma/Downloads/HealthRiskPredictionProject/models/health_risk_model_demo.pkl"
scaler_path = "C:/Users/tanma/Downloads/HealthRiskPredictionProject/models/health_risk_scaler_demo.pkl"
joblib.dump(model, demo_model_path)
joblib.dump(scaler, scaler_path)

demo_model_path, scaler_path
