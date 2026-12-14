from src.petsystem.database.database import get_connection
from src.petsystem.models.animal import Animal

def _map(row) -> Animal:
    return Animal(*row)

def create(name, species, breed, birth_date, admission_date, is_healthy, emotional_state, vet_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO animals(name, species, breed, birth_date, admission_date, is_healthy, emotional_state, vet_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, species, breed, birth_date, admission_date, is_healthy, emotional_state, vet_id))
    conn.commit()
    conn.close()

def get_all() -> list[Animal]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT animal_id, name, species, breed, birth_date, admission_date, is_healthy, emotional_state, vet_id
        FROM animals
    """)
    rows = cur.fetchall()
    conn.close()
    return [_map(row) for row in rows]