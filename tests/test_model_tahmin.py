import joblib
import pandas as pd
import pytest


MODEL_YOLLARI = {
    "Lojistik Regresyon": "models/logistic_regression.pkl",
    "Karar Ağacı": "models/decision_tree.pkl",
    "Rastgele Orman": "models/random_forest.pkl",
    "Gradient Boosting": "models/gradient_boosting.pkl"
}


@pytest.mark.parametrize("model_adi, model_yolu", MODEL_YOLLARI.items())
def test_model_tahmin_uretiyor(model_adi, model_yolu):

    model = joblib.load(model_yolu)

    sutunlar = model.feature_names_in_

    yeni_veri = pd.DataFrame(
        0,
        index=[0],
        columns=sutunlar
    )

    yeni_veri["Age_Days"] = 365

    tahmin = model.predict_proba(yeni_veri)

    assert tahmin.shape == (1, 2)
    assert 1 in model.classes_
    assert 0 <= tahmin[0].sum() <= 1.000001