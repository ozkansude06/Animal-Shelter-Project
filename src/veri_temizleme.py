import pandas as pd

#Aşama 1

intakes = pd.read_csv("veri/Austin_Animal_Center_Intakes_(10_01_2013_to_05_05_2025)_20261118.csv")
outcomes = pd.read_csv("veri/Austin_Animal_Center_Outcomes_(10_01_2013_to_05_05_2025)_20261118.csv")

print("INTAKES BOYUTU:", intakes.shape)
print("OUTCOMES BOYUTU:", outcomes.shape)

print("\nINTAKES:")
print(intakes.head())

print("\nOUTCOMES:")
print(outcomes.head())

#Aşama 2

#Sütun isimleri
print("\n INTAKES SÜTUNLARI ")
print(intakes.columns.tolist())

print("\n OUTCOMES SÜTUNLARI ")
print(outcomes.columns.tolist())


#Veri tipleri
print("\n INTAKES VERİ TİPLERİ ")
print(intakes.dtypes)

print("\n OUTCOMES VERİ TİPLERİ ")
print(outcomes.dtypes)


#Eksik değerler
print("\n INTAKES EKSİK DEĞERLER ")
print(intakes.isnull().sum())

print("\n OUTCOMES EKSİK DEĞERLER ")
print(outcomes.isnull().sum())


#Tekrarlanan kayıtlar
print("\n TEKRAR EDEN KAYITLAR ")
print("Intakes:", intakes.duplicated().sum())
print("Outcomes:", outcomes.duplicated().sum())

#Aşama 3

#Tekrarlanan kayıtları görüntüleme

from IPython.display import display

print("\nINTAKES TEKRAR EDEN KAYITLAR:")
display(
    intakes[intakes.duplicated(keep=False)]
    .sort_values("Animal ID")
    .head(20)
)

print("\nOUTCOMES TEKRAR EDEN KAYITLAR:")
display(
    outcomes[outcomes.duplicated(keep=False)]
    .sort_values("Animal ID")
    .head(20)
)

# Tekrar kayıtların ayrıntılı kontrolü

print("INTAKES:")
print("Tekrar eden satır:", intakes.duplicated().sum())
print("Tekrar sonrası kalan satır:", len(intakes.drop_duplicates()))

print("\nOUTCOMES:")
print("Tekrar eden satır:", outcomes.duplicated().sum())
print("Tekrar sonrası kalan satır:", len(outcomes.drop_duplicates()))

#Aşama 4

# Tekrarlanan satırları temizleme

intakes_clean = intakes.drop_duplicates().copy()
outcomes_clean = outcomes.drop_duplicates().copy()

print("Temizlenmiş Intakes:", intakes_clean.shape)
print("Temizlenmiş Outcomes:", outcomes_clean.shape)

#Aşama 5

print("\nOUTCOME TYPE DAĞILIMI:")
print(outcomes_clean["Outcome Type"].value_counts(dropna=False))


print("\n--- OUTCOME TYPE YÜZDELERİ ---")

print(
    outcomes_clean["Outcome Type"]
    .value_counts(normalize=True, dropna=False) * 100
)


#Aşama 6

# Outcome Type eksik kayıtlar

eksik_sonuclar = outcomes_clean[
    outcomes_clean["Outcome Type"].isnull()
]

print("Eksik Outcome Type kayıt sayısı:", len(eksik_sonuclar))

print("\nEksik sonuç kayıtlarının bilgileri:")
print(eksik_sonuclar.to_string(index=False))

print("\nEksik cinsiyet kayıtları:")

print(intakes_clean[intakes_clean["Sex upon Intake"].isnull()])

print(outcomes_clean[outcomes_clean["Sex upon Outcome"].isnull()])


print("\nEksik yaş kayıtları:")

print(outcomes_clean[outcomes_clean["Age upon Outcome"].isnull()])

#Aşama 7

# Tarih sütunlarını tarih formatına dönüştürme
intakes_clean["DateTime"] = pd.to_datetime(
    intakes_clean["DateTime"],
    format="mixed",
    errors="coerce",
    utc=True
)

outcomes_clean["DateTime"] = pd.to_datetime(
    outcomes_clean["DateTime"],
    format="mixed",
    errors="coerce",
    utc=True
)

# Animal ID tekrar sayılarını incele
print("\n--- AYNI ANIMAL ID BİRDEN FAZLA KEZ VAR MI? ---")

print("Intakes tekrar eden Animal ID sayısı:",
      intakes_clean["Animal ID"].duplicated().sum())

print("Outcomes tekrar eden Animal ID sayısı:",
      outcomes_clean["Animal ID"].duplicated().sum())

# Tarih aralıklarını incele
print("\n--- TARİH ARALIKLARI ---")

print("İlk intake:", intakes_clean["DateTime"].min())
print("Son intake:", intakes_clean["DateTime"].max())

print("İlk outcome:", outcomes_clean["DateTime"].min())
print("Son outcome:", outcomes_clean["DateTime"].max())

#Aşama 8

# Birden fazla kaydı bulunan hayvanları incele

tekrarli_id = intakes_clean[
    intakes_clean["Animal ID"].duplicated(keep=False)
]

# En fazla kaydı bulunan 5 hayvan
en_cok_kayit = tekrarli_id["Animal ID"].value_counts().head(5)

print("\n--- EN ÇOK GİRİŞ KAYDI BULUNAN 5 HAYVAN ---")
print(en_cok_kayit)

# İlk hayvanın bütün giriş kayıtlarını göster
ornek_id = en_cok_kayit.index[0]

print("\n--- ÖRNEK HAYVANIN GİRİŞ KAYITLARI ---")
print(
    intakes_clean[
        intakes_clean["Animal ID"] == ornek_id
    ][["Animal ID", "DateTime", "Intake Type", "Intake Condition"]]
    .sort_values("DateTime")
)

print("\n--- AYNI HAYVANIN ÇIKIŞ KAYITLARI ---")
print(
    outcomes_clean[
        outcomes_clean["Animal ID"] == ornek_id
    ][["Animal ID", "DateTime", "Outcome Type"]]
    .sort_values("DateTime")
)

#Aşama 9

ornek_id = "A721033"

ornek_intake = intakes_clean[
    intakes_clean["Animal ID"] == ornek_id
].sort_values("DateTime")

ornek_outcome = outcomes_clean[
    outcomes_clean["Animal ID"] == ornek_id
].sort_values("DateTime")

print("\n--- GİRİŞ KAYITLARI ---")
print(ornek_intake[
    ["Animal ID", "DateTime", "Intake Type"]
].to_string(index=False))

print("\n--- ÇIKIŞ KAYITLARI ---")
print(ornek_outcome[
    ["Animal ID", "DateTime", "Outcome Type"]
].to_string(index=False))


#Aşama 10

# Eksik sonuç türlerini çıkar
outcomes_valid = outcomes_clean.dropna(
    subset=["Outcome Type"]
).copy()

# Her çıkış kaydına benzersiz numara ver
outcomes_sorted = outcomes_valid.copy()
outcomes_sorted = outcomes_sorted.rename(
    columns={"DateTime": "Outcome_DateTime"}
)
outcomes_sorted["_outcome_row_id"] = range(len(outcomes_sorted))

# Giriş kayıtlarını hazırla
intakes_sorted = intakes_clean.copy()

# Tarihe göre sırala
outcomes_sorted = outcomes_sorted.sort_values("Outcome_DateTime")
intakes_sorted = intakes_sorted.sort_values("DateTime")

# Her çıkışı, kendisinden önceki en son girişle eşleştir
eslesmis_veri = pd.merge_asof(
    outcomes_sorted,
    intakes_sorted,
    left_on="Outcome_DateTime",
    right_on="DateTime",
    by="Animal ID",
    direction="backward",
    suffixes=("_Outcome", "_Intake")
)

# Eşleşmeyen çıkışları çıkar
eslesmis_veri = eslesmis_veri.dropna(
    subset=["DateTime"]
).copy()

# Hedef değişken
eslesmis_veri["Adoption"] = (
    eslesmis_veri["Outcome Type"] == "Adoption"
).astype(int)

print("\n--- YENİ EŞLEŞTİRME KONTROLÜ ---")
print("Eşleşen kayıt sayısı:", len(eslesmis_veri))

print(
    "Birden fazla kullanılan çıkış kaydı:",
    eslesmis_veri["_outcome_row_id"].duplicated().sum()
)

print("\n--- SAHİPLENDİRME DAĞILIMI ---")
print(eslesmis_veri["Adoption"].value_counts())

print("\n--- ÖRNEK KAYITLAR ---")
print(eslesmis_veri[
    ["Animal ID", "DateTime", "Outcome_DateTime",
     "Outcome Type", "Adoption"]
].head(10).to_string(index=False))


#Aşama 11

print(
    "Birden fazla kullanılan giriş kaydı:",
    eslesmis_veri["DateTime"].groupby(
        [eslesmis_veri["Animal ID"], eslesmis_veri["DateTime"]]
    ).size().gt(1).sum()
)

giris_tekrar = (
    eslesmis_veri.groupby(["Animal ID", "DateTime"])
    .filter(lambda grup: len(grup) > 1)
    .sort_values(["Animal ID", "DateTime"])
)

print(giris_tekrar[
    ["Animal ID", "DateTime", "Outcome_DateTime", "Outcome Type"]
].head(30).to_string(index=False))

eslesmis_veri = (
    eslesmis_veri
    .sort_values("Outcome_DateTime")
    .drop_duplicates(
        subset=["Animal ID", "DateTime"],
        keep="first"
    )
    .copy()
)

print("Temizlenmiş eşleşme sayısı:", len(eslesmis_veri))
print("Kalan giriş çakışması:",
      eslesmis_veri.duplicated(["Animal ID", "DateTime"]).sum())

#Aşama 12

print(eslesmis_veri.columns.tolist())

kullanilacak_sutunlar = [
    "Animal Type_Intake",
    "Sex upon Intake",
    "Age upon Intake",
    "Breed_Intake",
    "Color_Intake",
    "Intake Type",
    "Intake Condition",
    "Adoption"
]

model_verisi = eslesmis_veri[kullanilacak_sutunlar].copy()

print(model_verisi.head())
print("\nVeri boyutu:", model_verisi.shape)

print(model_verisi.isnull().sum())

model_verisi["Sex upon Intake"] = (
    model_verisi["Sex upon Intake"].fillna("Unknown")
)

print(model_verisi.isnull().sum().sum())

model_verisi = pd.get_dummies(
    model_verisi,
    columns=[
        "Animal Type_Intake",
        "Sex upon Intake",
        "Breed_Intake",
        "Color_Intake",
        "Intake Type",
        "Intake Condition"
    ],
    dtype=int
)

print("Yeni veri boyutu:", model_verisi.shape)
print(model_verisi.head())

model_verisi = eslesmis_veri[
    [
        "Animal Type_Intake",
        "Sex upon Intake",
        "Age upon Intake",
        "Breed_Intake",
        "Color_Intake",
        "Intake Type",
        "Intake Condition",
        "Adoption"
    ]
].copy()

model_verisi["Sex upon Intake"] = model_verisi["Sex upon Intake"].fillna("Unknown")

# Yaşı gün cinsinden sayısallaştır
yas = model_verisi["Age upon Intake"].str.extract(
    r"(\d+)\s*(year|month|week|day)"
)

carpan = {"year": 365, "month": 30, "week": 7, "day": 1}

model_verisi["Age_Days"] = (
    pd.to_numeric(yas[0]) * yas[1].map(carpan)
).fillna(0)

model_verisi = model_verisi.drop(columns=["Age upon Intake"])

for sutun in ["Breed_Intake", "Color_Intake"]:
    sayilar = model_verisi[sutun].value_counts()
    model_verisi[sutun] = model_verisi[sutun].apply(
        lambda x: x if sayilar[x] >= 100 else "Other"
    )

print(model_verisi.shape)


model_verisi = pd.get_dummies(
    model_verisi,
    columns=[
        "Animal Type_Intake",
        "Sex upon Intake",
        "Breed_Intake",
        "Color_Intake",
        "Intake Type",
        "Intake Condition"
    ],
    dtype=int
)

print("Son veri boyutu:", model_verisi.shape)

print(model_verisi.columns.tolist())
model_verisi.to_csv("model_verisi.csv", index=False)