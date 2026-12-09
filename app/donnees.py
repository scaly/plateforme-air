"""Lecture des données ouvertes (fichiers CSV du dossier data)."""
import csv
from functools import lru_cache

from app.config import DOSSIER_DONNEES


@lru_cache
def stations() -> list[dict]:
    with open(DOSSIER_DONNEES / "stations.csv", encoding="utf-8") as f:
        return [
            {**ligne, "latitude": float(ligne["latitude"]), "longitude": float(ligne["longitude"])}
            for ligne in csv.DictReader(f)
        ]


@lru_cache
def mesures() -> list[dict]:
    with open(DOSSIER_DONNEES / "mesures.csv", encoding="utf-8") as f:
        return [
            {
                "station": ligne["station"],
                "date": ligne["date"],
                "pm25": float(ligne["pm25"]),
                "o3": float(ligne["o3"]),
                "no2": float(ligne["no2"]),
                "indice": int(ligne["indice"]),
            }
            for ligne in csv.DictReader(f)
        ]


def categorie(indice: int) -> str:
    """Catégorie de l'indice de la qualité de l'air."""
    if indice <= 25:
        return "bon"
    if indice <= 50:
        return "acceptable"
    return "mauvais"
