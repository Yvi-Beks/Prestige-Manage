# Architecture

PrestigeManager suit une architecture frontend/backend séparée.

- `frontend/` : application React + TypeScript, interface et appels HTTP.
- `backend/config/` : configuration Django, URLs, sécurité et base de données.
- `backend/properties/` : catalogue des biens immobiliers.
- `backend/bookings/` : réservations, règles de dates et contrôle des conflits.
- `docker-compose.yml` : environnement local avec PostgreSQL, API et interface.
- `.github/workflows/ci.yml` : vérification automatisée du backend et compilation du frontend.

## Flux d'authentification
Le client envoie les identifiants à `POST /api/token/`. Django REST Framework Simple JWT retourne un access token et un refresh token. Les appels protégés transmettent le jeton d'accès via `Authorization: Bearer`.

## Règles de réservation
Les périodes sont traitées comme des intervalles semi-ouverts : une réservation se termine à la date de départ, ce qui permet une nouvelle arrivée le même jour. Les réservations en attente ou confirmées bloquent les périodes qui se chevauchent.

## Sécurité et limites
Les secrets doivent être fournis par variables d'environnement et ne doivent jamais être commités. La configuration par défaut est destinée au développement local, pas à une mise en production. Avant déploiement, configurer HTTPS, des secrets forts, des hôtes autorisés, une base managée, les sauvegardes et une stratégie de logs.
