import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

data = pd.read_csv("../diabetes.csv")

data = data[["Age", "BMI", "Glucose", "BloodPressure", "Outcome"]]

X = data.drop("Outcome", axis=1)
y = data["Outcome"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(random_state=42)

model.fit(X_train, y_train)

joblib.dump(model, "health_model.pkl")

print("✅ Model trained and saved")