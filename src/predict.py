import joblib
import pandas as pd

model = joblib.load("models/model.pkl")

def predict_income(data):

    df = pd.DataFrame([data])

    print(df.columns.tolist())

    prediction = model.predict(df)

    return prediction[0]