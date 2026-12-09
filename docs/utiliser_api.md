# Utiliser l'API

| Route | Ce qu'elle renvoie | Exemple |
|---|---|---|
| `GET /sante` | L'état de l'API | `/sante` |
| `GET /stations` | Toutes les stations | `/stations` |
| `GET /stations/{code}` | Une station | `/stations/ST01` |
| `GET /mesures` | Les mesures, filtrées par station et par date | `/mesures?station=ST01&date=2026-10-01` |
| `GET /indice/{code}` | L'indice le plus récent d'une station et sa catégorie | `/indice/ST03` |

La page `/docs` de l'API décrit chaque route et permet de l'essayer.
