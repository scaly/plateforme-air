"""Tests unitaires de l'API."""
from fastapi.testclient import TestClient

from app.donnees import categorie
from app.main import app

client = TestClient(app)


def test_sante_repond():
    reponse = client.get("/sante")
    assert reponse.status_code == 200
    assert reponse.json() == {"etat": "ok"}


def test_six_stations():
    assert len(client.get("/stations").json()) == 6


def test_station_inconnue_donne_404():
    assert client.get("/stations/ST99").status_code == 404


def test_mesures_filtrees_par_station_et_date():
    mesures = client.get("/mesures", params={"station": "ST01", "date": "2026-10-01"}).json()
    assert len(mesures) == 1
    assert mesures[0]["station"] == "ST01"


def test_indice_recent_est_le_dernier_jour():
    reponse = client.get("/indice/ST03").json()
    assert reponse["date"] == "2026-10-30"
    assert reponse["categorie"] in ("bon", "acceptable", "mauvais")


def test_categories_de_l_indice():
    assert categorie(20) == "bon"
    assert categorie(40) == "acceptable"
    assert categorie(75) == "mauvais"
