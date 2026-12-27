"""Configuration commune du projet : une seule source de vérité pour les deux blocs."""
from pathlib import Path

TICKER = "TTE.PA"            # TotalEnergies (Euronext Paris, Yahoo Finance)
DEBUT = "2010-01-01"         # début du téléchargement d'Agam
FIN = "2026-12-26"           # fin du téléchargement (dernière séance : 24/12/2026)
COLONNE_PRIX = "Close"       # téléchargé avec auto_adjust=True : Close est déjà ajusté
DEBUT_TEST = "2025-01-01"    # période la plus récente, réservée au test
HORIZON = 5                  # la cible regarde 5 séances en avant
N_SPLITS_CV = 5              # nombre de blocs de la validation croisée chronologique
GRAINE = 42

RACINE = Path(__file__).resolve().parent
CHEMIN_DONNEES = RACINE / "totalenergies.csv"
