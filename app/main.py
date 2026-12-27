
import streamlit as st
import pandas as pd
import joblib
import os
import gdown

st.set_page_config(
    page_title="Hayvan Sahiplendirme Tahmini",
    page_icon="♥",
    layout="centered"
)

st.title(" Hayvan Sahiplendirme Tahmini")
st.write(
    "♥Hayvanın özelliklerini seçerek sahiplendirilme♥ "
    "olasılığını tahmin edebilirsiniz."
)

# Eğitim verisini yükle
DOSYA_YOLU = "model_verisi.csv"
DOSYA_ID = "1emAge-9FVu7wAA96sl583ccGt06aJPwh"

if not os.path.exists(DOSYA_YOLU):
    url = f"https://drive.google.com/uc?id={DOSYA_ID}"
    gdown.download(url, DOSYA_YOLU, quiet=False)

egitim_verisi = pd.read_csv(DOSYA_YOLU)
ozellik_sutunlari = egitim_verisi.drop(
    "Adoption", axis=1
).columns

# Kategorileri eğitim verisinden al
def kategorileri_getir(on_ek):
    return [
        sutun[len(on_ek):]
        for sutun in ozellik_sutunlari
        if sutun.startswith(on_ek)
    ]

# Türkçe görünen seçenekler ve modelin beklediği değerler
ceviriler = {
    "Dog": "Köpek",
    "Cat": "Kedi",
    "Bird": "Kuş",
    "Livestock": "Çiftlik Hayvanı",
    "Other": "Diğer",

    "Intact Female": "Kısırlaştırılmamış Dişi",
    "Intact Male": "Kısırlaştırılmamış Erkek",
    "Neutered Male": "Kısırlaştırılmış Erkek",
    "Spayed Female": "Kısırlaştırılmış Dişi",
    "Unknown": "Bilinmiyor",

    "Abandoned": "Terk Edilmiş",
    "Euthanasia Request": "Ötanazi Talebi",
    "Owner Surrender": "Sahibi Tarafından Bırakılmış",
    "Public Assist": "Kamu Yardımı",
    "Stray": "Sokak Hayvanı",
    "Wildlife": "Yaban Hayatı",

    "Aged": "Yaşlı",
    "Feral": "Vahşi",
    "Injured": "Yaralı",
    "Normal": "Normal",
    "Nursing": "Emziren",
    "Other": "Diğer",
    "Sick": "Hasta",
    "Unknown": "Bilinmiyor"
}

def secim_yap(on_ek, baslik):
    secenekler = kategorileri_getir(on_ek)
    secilen = st.selectbox(
        baslik,
        secenekler,
        format_func=lambda x: ceviriler.get(x, x)
    )
    return secilen

# Modelleri yükle
modeller = {
    "Lojistik Regresyon": joblib.load("models/logistic_regression.pkl"),
    "Karar Ağacı": joblib.load("models/decision_tree.pkl"),
    "Rastgele Orman": joblib.load("models/random_forest.pkl"),
    "Gradient Boosting": joblib.load("models/gradient_boosting.pkl")
}

st.subheader(" Hayvan Bilgileri")

hayvan_turu = secim_yap(
    "Animal Type_Intake_", "Hayvan Türü"
)

cinsiyet = secim_yap(
    "Sex upon Intake_", "Cinsiyet"
)

yas = st.number_input(
    "Yaş (gün)",
    min_value=0,
    max_value=10000,
    value=365
)

irk = secim_yap(
    "Breed_Intake_", "Irk"
)

renk = secim_yap(
    "Color_Intake_", "Renk"
)

gelis_sekli = secim_yap(
    "Intake Type_", "Barınağa Geliş Şekli"
)

durum = secim_yap(
    "Intake Condition_", "Barınağa Geldiğindeki Durumu"
)

if st.button("🐾 Sahiplendirilme Olasılığını Hesapla"):

    yeni_veri = pd.DataFrame(
        0,
        index=[0],
        columns=ozellik_sutunlari
    )

    yeni_veri["Age_Days"] = yas

    kategoriler = {
        "Animal Type_Intake_": hayvan_turu,
        "Sex upon Intake_": cinsiyet,
        "Breed_Intake_": irk,
        "Color_Intake_": renk,
        "Intake Type_": gelis_sekli,
        "Intake Condition_": durum
    }

    for on_ek, deger in kategoriler.items():
        kolon = on_ek + deger
        if kolon in yeni_veri.columns:
            yeni_veri.loc[0, kolon] = 1

    st.subheader("📊 Tahmin Sonuçları")

    for isim, model in modeller.items():
        olasiliklar = model.predict_proba(yeni_veri)[0]
        pozitif_index = list(model.classes_).index(1)
        olasilik = olasiliklar[pozitif_index] * 100

        st.write(f"**{isim}: %{olasilik:.2f}**")
        st.progress(int(round(olasilik)))

    st.info(
        "Bu sonuçlar, Austin Animal Center verilerinde "
        "doğrudan Adoption olarak kaydedilme olasılığını "
        "tahmin eder. Kesin sonuç veya garanti değildir."
    )
