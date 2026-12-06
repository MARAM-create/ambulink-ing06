from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
import psycopg2

app = FastAPI(title="AmbuLink API")


def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        database=os.getenv("DB_NAME", "ambulink"),
        user=os.getenv("DB_USER", "ambulink"),
        password=os.environ["DB_PASSWORD"]  # no default: secrets stay out of the code
    )


class Ambulance(BaseModel):
    name: str
    status: str = "available"
    lat: float | None = None
    lon: float | None = None


class Position(BaseModel):
    lat: float
    lon: float


@app.get("/")
def home():
    return {"message": "Welcome to AmbuLink API"}


@app.get("/health")
def health():
    try:
        conn = get_db_connection()
        conn.close()
        return {"api": "running", "database": "connected"}
    except Exception:
        # 503 so that monitoring tools detect the failure
        raise HTTPException(status_code=503, detail="database disconnected")


@app.post("/ambulances", status_code=201)
def add_ambulance(ambulance: Ambulance):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO ambulances (name, status, lat, lon)
        VALUES (%s, %s, %s, %s)
        RETURNING id;
        """,
        (ambulance.name, ambulance.status, ambulance.lat, ambulance.lon)
    )

    ambulance_id = cursor.fetchone()[0]

    conn.commit()
    cursor.close()
    conn.close()

    return {"message": "Ambulance registered successfully", "id": ambulance_id}


@app.get("/ambulances")
def list_ambulances():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, name, status, lat, lon, updated_at FROM ambulances ORDER BY id;"
    )
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return [
        {
            "id": r[0],
            "name": r[1],
            "status": r[2],
            "lat": r[3],
            "lon": r[4],
            "updated_at": str(r[5])
        }
        for r in rows
    ]


@app.put("/ambulances/{ambulance_id}/position")
def update_position(ambulance_id: int, position: Position):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE ambulances
        SET lat = %s, lon = %s, updated_at = now()
        WHERE id = %s
        RETURNING id;
        """,
        (position.lat, position.lon, ambulance_id)
    )
    row = cursor.fetchone()

    conn.commit()
    cursor.close()
    conn.close()

    if row is None:
        raise HTTPException(status_code=404, detail="ambulance not found")

    return {"message": "Position updated", "id": ambulance_id}