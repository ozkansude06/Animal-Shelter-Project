import pandas as pd
import matplotlib.pyplot as plt

# 1

df = pd.read_csv("model_verisi.csv")

dagilim = df["Adoption"].value_counts()

plt.bar(
    ["Sahiplendirilmedi", "Sahiplendirildi"],
    [dagilim[0], dagilim[1]]
)

plt.title("Sahiplendirme Dağılımı")
plt.ylabel("Hayvan Sayısı")
plt.show()

#2

turler = [
    sutun for sutun in df.columns
    if sutun.startswith("Animal Type_Intake_")
]

oranlar = {}

for sutun in turler:
    oranlar[sutun.replace("Animal Type_Intake_", "")] = (
        df.loc[df[sutun] == 1, "Adoption"].mean() * 100
    )

pd.Series(oranlar).plot(kind="bar", figsize=(8, 5))

plt.title("Hayvan Türüne Göre Sahiplendirme Oranı")
plt.ylabel("Sahiplendirme Oranı (%)")
plt.xlabel("Hayvan Türü")
plt.tight_layout()
plt.show()

#3

giris_turleri = [
    sutun for sutun in df.columns
    if sutun.startswith("Intake Type_")
]

oranlar = {}

for sutun in giris_turleri:
    oranlar[sutun.replace("Intake Type_", "")] = (
        df.loc[df[sutun] == 1, "Adoption"].mean() * 100
    )

pd.Series(oranlar).sort_values(ascending=False).plot(
    kind="bar", figsize=(9, 5)
)

plt.title("Giriş Türüne Göre Sahiplendirme Oranı")
plt.ylabel("Sahiplendirme Oranı (%)")
plt.xlabel("Giriş Türü")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


df["Yas_Grubu"] = pd.cut(
    df["Age_Days"],
    bins=[-1, 30, 180, 365, 1825, 36500],
    labels=["0-1 Ay", "1-6 Ay", "6-12 Ay", "1-5 Yaş", "5+ Yaş"]
)

yas_orani = df.groupby("Yas_Grubu", observed=False)["Adoption"].mean() * 100

yas_orani.plot(kind="bar", figsize=(8, 5))

plt.title("Yaş Grubuna Göre Sahiplendirme Oranı")
plt.ylabel("Sahiplendirme Oranı (%)")
plt.xlabel("Yaş Grubu")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()