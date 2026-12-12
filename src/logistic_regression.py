import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report
from sklearn.pipeline import make_pipeline

df = pd.read_csv("model_verisi.csv")

X = df.drop("Adoption", axis=1)
y = df["Adoption"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)

model.fit(X_train, y_train)
joblib.dump(model, "models/logistic_regression.pkl")

tahmin = model.predict(X_test)

print("Doğruluk:", accuracy_score(y_test, tahmin))
print(classification_report(y_test, tahmin))