# Dictionnaire des données

## stations.csv

| Colonne | Type | Description |
|---|---|---|
| code | texte | Code unique de la station, par exemple ST01 |
| nom | texte | Nom de la station |
| quartier | texte | Quartier où se trouve la station |
| latitude, longitude | nombre | Position de la station |

## mesures.csv

| Colonne | Type | Unité | Description |
|---|---|---|---|
| station | texte | | Code de la station |
| date | date | AAAA-MM-JJ | Jour de la mesure |
| pm25 | nombre | µg/m³ | Particules fines, moyenne du jour |
| o3 | nombre | ppb | Ozone, moyenne du jour |
| no2 | nombre | ppb | Dioxyde d'azote, moyenne du jour |
| indice | entier | | Indice de la qualité de l'air (bon jusqu'à 25, acceptable jusqu'à 50, mauvais au delà) |
