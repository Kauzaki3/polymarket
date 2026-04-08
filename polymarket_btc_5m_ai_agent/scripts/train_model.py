
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv("data/features.csv")

X = df[["ema9","ema21","rsi","volume"]]
y = df["target"]

X_train,X_test,y_train,y_test = train_test_split(
X,y,test_size=0.2,random_state=42
)

model = RandomForestClassifier()

model.fit(X_train,y_train)

accuracy = model.score(X_test,y_test)

print("model accuracy:",accuracy)

joblib.dump(model,"models/btc_model.pkl")
