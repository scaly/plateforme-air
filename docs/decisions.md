# Registre des décisions
Équipe : TEAM_420-D30-BB_LABS

## 2026-12-09 — Rôles et responsabilités

- Joanes (scaly) est responsable du dépôt. Il le crée, rédige les règles de travail et relit ce registre.
- Pharr (pharedox) relit les règles de travail et rédige ce registre.

## 2026-12-09 — Dépôt public

Le dépôt est public parce que le cours le demande : les approbations avant une mise en production sont gratuites sur un dépôt public. Le projet de départ ne contient aucun secret.

## 2026-12-09 - Vérification à chaque envoi

ruff, puis pytest, tournent à chaque envoi et à chaque demande de fusion. Une modification qui casse le style ou les tests n’entre pas dans main.

## 2026-12-09 - Mot de passe publié

L’ancien mot de passe était écrit en clair dans app/config.py, dans un dépôt public. Il ne sert plus. Le code lit BD_MOT_DE_PASSE dans l’environnement. La nouvelle valeur est un secret du dépôt.