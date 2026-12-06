# AmbuLink - Test PFE ING-06

This is my project for the AmbuLink PFE test (ING-06).
It has a simple API to manage ambulances and a PostgreSQL database.
Everything runs with Docker Compose. All the data is fake.

## How to run it

```
cp .env.example .env
docker compose up -d --build
docker compose ps
```

Then open http://localhost:8000/docs to test the API.

## What the API does

- `GET /health` : check if the API and the database are working
- `GET /ambulances` : see all the ambulances with their position
- `POST /ambulances` : add a new ambulance
- `PUT /ambulances/{id}/position` : update the GPS position of an ambulance

## Tests

## Tests

Containers running:
![compose ps](docs/01-compose-ps.png)

List of ambulances:
![list](docs/02-list.png)

Add an ambulance:
![post](docs/03-post.png)

Update GPS position:
![position](docs/04-put-position.png)

## Some choices I made

- The API waits until the database is ready before starting
- The database is not open to the outside, only the API can use it
- The data is saved in a volume, so it is not lost when containers restart
- The API container does not run as root
- Passwords are in the .env file, which is not pushed to GitHub

## Deployment plan

My deployment plan is here: [docs/deployment-plan.md](docs/deployment-plan.md)

## Author

Maram Rabeh - Cloud & DevSecOps student at ESPRIT