#import pandas as pd
#from sklearn.model_selection import train_test_split
#from sklearn.tree import DecisionTreeClassifier
#from sklearn.metrics import accuracy_score, classification_report
#
#df = pd.read_csv("model_verisi.csv")
#
#X = df.drop("Adoption", axis=1)
#y = df["Adoption"]
#
#X_train, X_test, y_train, y_test = train_test_split(
#  X, y, test_size=0.2, random_state=42, stratify=y
#)
#
#model = DecisionTreeClassifier(
#    max_depth=15,
#    min_samples_split=20,
#   min_samples_leaf=10,
#   random_state=42
#
#
#
#model.fit(X_train, y_train)
#
#tahmin = model.predict(X_test)
#
#print("Doğruluk:", accuracy_score(y_test, tahmin))
#print(classification_report(y_test, tahmin))


import pandas as pd
import joblib
from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report

df = pd.read_csv("model_verisi.csv")

X = df.drop("Adoption", axis=1)
y = df["Adoption"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

parametreler = {
    "max_depth": [8, 10, 12, 15, 20, None],
    "min_samples_split": [2, 10, 20, 50],
    "min_samples_leaf": [1, 5, 10, 20],
    "criterion": ["gini", "entropy"]
}

arama = RandomizedSearchCV(
    DecisionTreeClassifier(random_state=42),
    parametreler,
    n_iter=12,
    cv=3,
    scoring="accuracy",
    n_jobs=-1,
    random_state=42
)

arama.fit(X_train, y_train)
joblib.dump(arama.best_estimator_, "models/decision_tree.pkl")

model = arama.best_estimator_
tahmin = model.predict(X_test)

print("En iyi ayarlar:", arama.best_params_)
print("Doğruluk:", accuracy_score(y_test, tahmin))
print(classification_report(y_test, tahmin))