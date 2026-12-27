"""Bloc B (Aboubacar) : cible et baseline.

Convention (consignes de Bechir) : on se place à la clôture de la séance t.
- Rendement de la séance t : R_t = (P_t - P_{t-1}) / P_{t-1}, P = clôture ajustée
  (même définition que dans le notebook d'Agam : pct_change).
- Cible y_t : écart-type des rendements R_{t+1}, ..., R_{t+5}.
- Baseline b_t : même calcul sur R_{t-4}, ..., R_t (les 5 derniers rendements connus à t).
"""
import pandas as pd

from config import HORIZON


def rendements(prix: pd.Series) -> pd.Series:
    """Rendements journaliers simples à partir de la clôture ajustée."""
    return prix.pct_change().rename("rendement")


def construire_baseline(prix: pd.Series, horizon: int = HORIZON) -> pd.Series:
    """Écart-type des `horizon` derniers rendements connus à la clôture de t."""
    return rendements(prix).rolling(horizon).std().rename("baseline")


def construire_cible(prix: pd.Series, horizon: int = HORIZON) -> pd.Series:
    """Écart-type des rendements de t+1 à t+horizon.

    rolling(horizon).std() à la date t+horizon porte sur R_{t+1}..R_{t+horizon} ;
    shift(-horizon) ramène cette valeur à la date t. Les `horizon` dernières
    dates n'ont pas de futur : leur cible vaut NaN.
    """
    return rendements(prix).rolling(horizon).std().shift(-horizon).rename("y")
