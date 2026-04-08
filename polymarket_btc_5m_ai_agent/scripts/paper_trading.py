
import pandas as pd
import joblib

df = pd.read_csv("data/features.csv")

model = joblib.load("models/btc_model.pkl")

wins = 0
trades = 0

for i in range(len(df)-1):

    row = df.iloc[i]

    X = [[row["ema9"],row["ema21"],row["rsi"],row["volume"]]]

    pred = model.predict(X)[0]

    if pred == row["target"]:
        wins += 1

    trades += 1

print("Total trades:",trades)
print("Wins:",wins)
print("Winrate:",wins/trades)
