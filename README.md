# ambulink-ing06

API simple (FastAPI) + base PostgreSQL pour gérer une flotte d'ambulances, lancées avec Docker Compose.
Données fictives.

## Lancer

```bash
cp .env.example .env
docker compose up -d --build
```

API : http://localhost:8000/docs

## Endpoints

- `GET /health` : état de l'API et de la base
- `GET /ambulances` : liste des ambulances
- `POST /ambulances` : ajouter une ambulance
- `PUT /ambulances/{id}/position` : mettre à jour la position GPS

## Choix techniques

- L'API attend que la base soit prête (healthcheck)
- La base n'est pas exposée à l'extérieur
- Les données sont conservées dans un volume
- Les secrets sont dans `.env`, jamais sur GitHub

## Plan de déploiement

Voir [docs/deployment-plan.pdf](docs/deployment-plan.pdf)