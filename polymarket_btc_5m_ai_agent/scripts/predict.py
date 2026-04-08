
import joblib
import pandas as pd

model = joblib.load("models/btc_model.pkl")

df = pd.read_csv("data/features.csv")

latest = df.iloc[-1][["ema9","ema21","rsi","volume"]]

prediction = model.predict([latest])[0]

if prediction == 1:
    print("Prediction: UP")
else:
    print("Prediction: DOWN")
