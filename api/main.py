
from fastapi import FastAPI
from pydantic import BaseModel
import os
import psycopg2

app = FastAPI(title="AmbuLink API")


def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        database=os.getenv("DB_NAME", "ambulink"),
        user=os.getenv("DB_USER", "ambulink"),
        password=os.getenv("DB_PASSWORD", "ambulink")
    )


class Ambulance(BaseModel):
    name: str
    status: str


@app.get("/")
def home():
    return {"message": "Welcome to AmbuLink API"}


@app.get("/health")
def health():
    try:
        conn = get_db_connection()
        conn.close()
        return {
            "api": "running",
            "database": "connected"
        }
    except Exception:
        return {
            "api": "running",
            "database": "disconnected"
        }


@app.post("/ambulances")
def add_ambulance(ambulance: Ambulance):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO ambulances (name, status)
        VALUES (%s, %s)
        RETURNING id;
        """,
        (ambulance.name, ambulance.status)
    )

    ambulance_id = cursor.fetchone()[0]

    conn.commit()
    cursor.close()
    conn.close()

    return {
        "message": "Ambulance registered successfully",
        "id": ambulance_id
    }
