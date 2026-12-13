import pandas as pd


def bos_ve_tekrarli_temizle(df: pd.DataFrame) -> pd.DataFrame:
    # Eksik satırları siler ve tekrar eden satırları kaldırır
    return df.dropna().drop_duplicates().reset_index(drop=True)


def test_veri_temizleme_calisiyor():
    ham_veri = pd.DataFrame({
        "tur": ["Kedi", "Kedi", None, "Köpek"],
        "yas": [2, 2, 4, 3],
    })
    temiz = bos_ve_tekrarli_temizle(ham_veri)

    # Beklenen: eksik satır ve tekrar satır gidince 2 satır kalmalı
    assert len(temiz) == 2
    assert list(temiz["tur"]) == ["Kedi", "Köpek"]


def test_bos_metin_temizleme():
    assert "  Pamuk  ".strip() == "Pamuk"