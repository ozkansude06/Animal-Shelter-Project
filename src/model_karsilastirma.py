
import pandas as pd
import matplotlib.pyplot as plt

sonuclar = {
    "Model": [
        "Logistic Regression",
        "Decision Tree",
        "Random Forest",
        "KNN",
        "Gradient Boosting"
    ],
    "Accuracy": [0.6805, 0.7046, 0.6994, 0.6630, 0.7004],
    "Precision": [0.64, 0.68, 0.67, 0.65, 0.68],
    "Recall": [0.78, 0.75, 0.77, 0.69, 0.72],
    "F1 Score": [0.70, 0.71, 0.71, 0.66, 0.70]
}

df = pd.DataFrame(sonuclar)

print("\nMODEL KARŞILAŞTIRMA TABLOSU")
print(df.to_string(index=False))

df.plot(
    x="Model",
    y=["Accuracy", "Precision", "Recall", "F1 Score"],
    kind="bar",
    figsize=(12, 6)
)

plt.title("Makine Öğrenmesi Modellerinin Karşılaştırılması")
plt.ylabel("Başarı Oranı")
plt.xlabel("Model")
plt.xticks(rotation=20)
plt.ylim(0, 1)
plt.legend(loc="lower right")
plt.tight_layout()
plt.show()
