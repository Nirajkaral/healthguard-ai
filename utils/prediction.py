import joblib
import pandas as pd

model = joblib.load("models/health_model.pkl")

def predict_health(age, bmi, glucose, bp):

    data = pd.DataFrame([{
        "Age": age,
        "BMI": bmi,
        "Glucose": glucose,
        "BloodPressure": bp
    }])

    prediction = model.predict(data)[0]

    probability = model.predict_proba(data)[0][1] * 100

    return prediction, round(probability, 2)
    