[![Intégration continue](https://github.com/scaly/plateforme-air/actions/workflows/ci.yml/badge.svg)](https://github.com/scaly/plateforme-air/actions/workflows/ci.yml)
# Plateforme de données ouvertes sur la qualité de l'air

API de données de la ville : stations de mesure, mesures de chaque jour et indice de la qualité de l'air.
Ce dépôt est le projet de session du cours 420-D30-BB, Développement et déploiement de solutions de données.

Équipe : Joanes (scaly) et Pharr (pharedox)

## Lancer l'API sur votre poste

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Ouvrez ensuite http://127.0.0.1:8000/docs : FastAPI y décrit chaque route et permet de l'essayer.

## Lancer les tests

```
pytest
```

## Structure du dépôt

| Dossier ou fichier | Contenu |
|---|---|
| `app/` | Le code de l'API (FastAPI) |
| `data/` | Les données ouvertes, en CSV |
| `tests/` | Les tests unitaires (pytest) |
| `docs/` | La documentation de l'API et des données |
| `requirements.txt` | Les dépendances Python |
