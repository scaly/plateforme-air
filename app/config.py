"""Configuration de l'API."""
import os
from pathlib import Path

DOSSIER_DONNEES = Path(__file__).resolve().parent.parent / "data"

# Base de données de production (utilisée à partir du laboratoire 4).
BASE_DE_DONNEES = {
    "hote": "localhost",
    "port": 5432,
    "nom": "qualite_air",
    "utilisateur": "air_app",
    "mot_de_passe": os.environ.get("BD_MOT_DE_PASSE", ""),
}
