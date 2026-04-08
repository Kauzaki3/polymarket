
import pandas as pd

df = pd.read_csv("data/btc_1m.csv")

df["return"] = df["close"].pct_change()

df["ema9"] = df["close"].ewm(span=9).mean()
df["ema21"] = df["close"].ewm(span=21).mean()

df["rsi"] = 100 - (100/(1 + df["return"].rolling(14).mean()))

df["target"] = (df["close"].shift(-5) > df["close"]).astype(int)

df.dropna(inplace=True)

df.to_csv("data/features.csv", index=False)

print("features generated")
