"""Tests du bloc B : la cible, la baseline et le découpage ne laissent pas fuir le futur."""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from config import HORIZON  # noqa: E402
from src.cible import construire_baseline, construire_cible, rendements  # noqa: E402
from src.decoupage import cv_chronologique, decouper_train_test  # noqa: E402


def prix_simules(n=600, graine=0):
    dates = pd.bdate_range("2022-01-03", periods=n)
    r = np.random.default_rng(graine).normal(0, 0.015, n)
    return pd.Series(100 * np.exp(np.cumsum(r)), index=dates, name="Adj Close")


def test_cible_egale_ecart_type_des_5_rendements_suivants():
    prix = prix_simules()
    r, y = rendements(prix), construire_cible(prix)
    for t in [10, 100, 300]:
        attendu = r.iloc[t + 1:t + 1 + HORIZON].std()
        assert np.isclose(y.iloc[t], attendu)


def test_baseline_egale_ecart_type_des_5_derniers_rendements():
    prix = prix_simules()
    r, b = rendements(prix), construire_baseline(prix)
    t = 200
    assert np.isclose(b.iloc[t], r.iloc[t - HORIZON + 1:t + 1].std())


def test_baseline_ne_depend_pas_du_futur():
    prix = prix_simules()
    modifie = prix.copy()
    modifie.iloc[301:] *= 1.5          # on change tout le futur après t = 300
    assert np.isclose(construire_baseline(prix).iloc[300],
                      construire_baseline(modifie).iloc[300])


def test_cible_vide_en_fin_de_serie():
    y = construire_cible(prix_simules())
    assert y.iloc[-HORIZON:].isna().all()
    assert y.iloc[-HORIZON - 1:-HORIZON].notna().all()


def test_purge_train_test():
    prix = prix_simules()
    tableau = pd.DataFrame({"y": construire_cible(prix)}).dropna()
    debut_test = str(tableau.index[400].date())
    train, test = decouper_train_test(tableau, debut_test=debut_test)
    position_dernier_train = tableau.index.get_loc(train.index[-1])
    position_premier_test = tableau.index.get_loc(test.index[0])
    # la cible du dernier point de train (t+1..t+5) s'arrête avant le test
    assert position_dernier_train + HORIZON < position_premier_test


def test_cv_respecte_ordre_et_ecart():
    X = np.arange(500).reshape(-1, 1)
    for idx_train, idx_val in cv_chronologique().split(X):
        assert idx_train.max() + HORIZON < idx_val.min()


def test_rendements_identiques_au_notebook_d_agam():
    prix = prix_simules()
    assert np.allclose(rendements(prix).dropna(), prix.pct_change().dropna())
