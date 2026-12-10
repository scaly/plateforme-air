"""API de données ouvertes sur la qualité de l'air."""
import os
from fastapi import FastAPI, HTTPException

from app import donnees

app = FastAPI(
    title="Qualité de l'air : données ouvertes",
    description="Stations de mesure, mesures de chaque jour et indice de la qualité de l'air.",
    version="0.1.0",
)


@app.get("/sante")
def sante() -> dict:
    """Indique que l'API répond."""
    return {"etat": "ok"}


@app.get("/stations")
def liste_stations() -> list[dict]:
    """Toutes les stations de mesure."""
    return donnees.stations()


@app.get("/stations/{code}")
def une_station(code: str) -> dict:
    """Une station, par son code (par exemple ST01)."""
    for station in donnees.stations():
        if station["code"] == code.upper():
            return station
    raise HTTPException(status_code=404, detail=f"Station {code} introuvable")


@app.get("/mesures")
def liste_mesures(station: str | None = None, date: str | None = None) -> list[dict]:
    """Les mesures, filtrées au besoin par station et par date (AAAA-MM-JJ)."""
    resultat = donnees.mesures()
    if station:
        resultat = [m for m in resultat if m["station"] == station.upper()]
    if date:
        resultat = [m for m in resultat if m["date"] == date]
    return resultat


@app.get("/indice/{code}")
def indice_recent(code: str) -> dict:
    """L'indice le plus récent d'une station, avec sa catégorie."""
    une_station(code)
    mesures = [m for m in donnees.mesures() if m["station"] == code.upper()]
    derniere = max(mesures, key=lambda m: m["date"])
    return {
        "station": derniere["station"],
        "date": derniere["date"],
        "indice": derniere["indice"],
        "categorie": donnees.categorie(derniere["indice"]),
    }
