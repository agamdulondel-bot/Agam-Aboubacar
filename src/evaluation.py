"""Bloc B : métriques et tableau comparatif, communs à tous les modèles."""
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error


def evaluer(y_vrai, y_pred) -> dict:
    """MAE et RMSE, dans l'unité de la cible (volatilité journalière)."""
    return {
        "MAE": float(mean_absolute_error(y_vrai, y_pred)),
        "RMSE": float(np.sqrt(mean_squared_error(y_vrai, y_pred))),
    }


def tableau_comparatif(y_vrai, predictions: dict) -> pd.DataFrame:
    """predictions = {"Baseline": ..., "Arbre": ..., "Forêt": ...}.
    Ajoute le gain relatif de MAE par rapport à la baseline."""
    lignes = {nom: evaluer(y_vrai, pred) for nom, pred in predictions.items()}
    df = pd.DataFrame(lignes).T
    if "Baseline" in df.index:
        df["Gain MAE vs baseline"] = 1 - df["MAE"] / df.loc["Baseline", "MAE"]
    return df
