"""Bloc B : découpage chronologique avec purge.

La cible de la date t utilise les rendements de t+1 à t+HORIZON. Une observation
d'entraînement placée juste avant la période de validation ou de test a donc une
cible qui « voit » cette période : on retire ces HORIZON observations (purge).
"""
import pandas as pd
from sklearn.model_selection import TimeSeriesSplit

from config import DEBUT_TEST, HORIZON, N_SPLITS_CV


def decouper_train_test(tableau: pd.DataFrame, debut_test: str = DEBUT_TEST,
                        horizon: int = HORIZON):
    """Sépare le tableau (indexé par date, trié) en train et test, avec purge."""
    if not tableau.index.is_monotonic_increasing:
        raise ValueError("Le tableau doit être trié par date croissante.")
    train = tableau[tableau.index < debut_test]
    test = tableau[tableau.index >= debut_test]
    train = train.iloc[:-horizon]          # purge avant le test
    return train, test


def cv_chronologique(n_splits: int = N_SPLITS_CV, horizon: int = HORIZON) -> TimeSeriesSplit:
    """Validation croisée chronologique : `gap` retire les `horizon` observations
    situées entre chaque bloc d'entraînement et le bloc de validation qui suit."""
    return TimeSeriesSplit(n_splits=n_splits, gap=horizon)
