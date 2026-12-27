"""Chargement du fichier de données téléchargé par Agam (bloc A)."""
import pandas as pd

from config import CHEMIN_DONNEES


def charger_donnees() -> pd.DataFrame:
    """DataFrame indexé par date croissante : Close, High, Low, Open, Volume.

    Le fichier est un CSV. Tant qu'il porte encore l'ancienne extension .xls,
    on le lit sous ce nom.
    """
    chemin = CHEMIN_DONNEES
    if not chemin.exists():
        chemin = CHEMIN_DONNEES.with_suffix(".xls")
    return pd.read_csv(chemin, index_col=0, parse_dates=True).sort_index()
