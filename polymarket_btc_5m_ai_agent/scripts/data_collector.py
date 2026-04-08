
import requests
import pandas as pd

url = "https://api.binance.com/api/v3/klines"

params = {
"symbol": "BTCUSDT",
"interval": "1m",
"limit": 1000
}

data = requests.get(url, params=params).json()

df = pd.DataFrame(data)

df = df[[0,1,2,3,4,5]]

df.columns = ["time","open","high","low","close","volume"]

df.to_csv("data/btc_1m.csv", index=False)

print("saved btc_1m.csv")
