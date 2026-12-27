"""Bloc B : score de la baseline sur la période de test.

À lancer depuis la racine du projet :  python score_baseline.py
"""
import pandas as pd

from config import COLONNE_PRIX
from src.cible import construire_baseline, construire_cible
from src.decoupage import decouper_train_test
from src.donnees import charger_donnees
from src.evaluation import evaluer

df = charger_donnees()
prix = df[COLONNE_PRIX]

tableau = pd.concat([construire_cible(prix), construire_baseline(prix)], axis=1).dropna()
train, test = decouper_train_test(tableau)

print(f"Apprentissage : {train.index.min().date()} -> {train.index.max().date()} ({len(train)} séances)")
print(f"Test          : {test.index.min().date()} -> {test.index.max().date()} ({len(test)} séances)")

scores = evaluer(test["y"], test["baseline"])
print(f"Baseline sur le test : MAE = {scores['MAE']:.5f}   RMSE = {scores['RMSE']:.5f}")
print(f"Volatilité moyenne réalisée sur le test : {test['y'].mean():.5f}")
