# PrestigeManager

Plateforme web de gestion immobilière et de réservation.

## Stack technique
- **Frontend :** React, TypeScript, Vite
- **Backend :** Python, Django, Django REST Framework
- **Authentification :** JWT (Simple JWT)
- **Base de données :** PostgreSQL
- **Environnement :** Docker Compose
- **Qualité :** tests Django et GitHub Actions

## Fonctionnalités prévues
- Authentification et gestion des accès
- Gestion des biens immobiliers
- Création et suivi des réservations
- Contrôle des chevauchements de réservation
- Tableau de bord synthétique
- API REST documentée par sa structure et ses endpoints

> Projet en cours de développement. Les paiements, notifications et le déploiement cloud sont des évolutions prévues ; aucun paiement réel n'est traité.

## Démarrage rapide (Docker)
1. Copier `.env.example` vers `.env`.
2. Lancer `docker compose up --build`.
3. API : http://localhost:8000/api/
4. Frontend : http://localhost:5173/

Pour créer un compte administrateur :
`docker compose exec backend python manage.py createsuperuser`

## Développement sans Docker
Backend :
```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows : .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Frontend :
```bash
cd frontend
npm install
npm run dev
```

Configurer les variables d'environnement à partir de `.env.example`. En local sans PostgreSQL, définir `DB_ENGINE=sqlite` et `DB_NAME=db.sqlite3`.

## API principale
- `POST /api/token/` : obtenir les tokens JWT
- `POST /api/token/refresh/` : renouveler un token
- `GET /api/properties/` : lister les biens
- `POST /api/properties/` : créer un bien (authentification requise)
- `GET /api/bookings/` : lister les réservations de l'utilisateur
- `POST /api/bookings/` : créer une réservation

## Qualité
```bash
cd backend && python manage.py test
cd frontend && npm run build
```

## Roadmap
- [x] Socle Django REST / React
- [x] Modèles biens et réservations
- [x] Authentification JWT
- [x] Prévention des conflits de réservation
- [ ] Rôles avancés et permissions métier
- [ ] Paiement simulé et notifications
- [ ] Déploiement AWS (documentation et infrastructure)

## Licence
À définir.
