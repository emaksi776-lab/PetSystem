from src.petsystem.database.database import get_connection
from src.petsystem.models.animal import Animal

def _map(row) -> Animal:
    return Animal(*row)

def create(name, species, breed, birth_date, admission_date,
           is_healthy, emotional_state, vet_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO animals(name, species, breed, birth_date, admission_date,
                            is_healthy, emotional_state, vet_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, species, breed, birth_date, admission_date,
          is_healthy, emotional_state, vet_id))
    conn.commit()
    conn.close()

def get_by_id(animal_id: int) -> Animal | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT animal_id, name, species, breed, birth_date, admission_date,
               is_healthy, emotional_state, vet_id
        FROM animals
        WHERE animal_id = ?
    """, (animal_id,))
    row = cur.fetchone()
    conn.close()
    return _map(row) if row else None

def get_all() -> list[Animal]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT animal_id, name, species, breed, birth_date, admission_date,
               is_healthy, emotional_state, vet_id
        FROM animals
        ORDER BY animal_id
    """)
    rows = cur.fetchall()
    conn.close()
    return [_map(row) for row in rows]

def update_state(animal_id: int, is_healthy: bool, emotional_state: str | None):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE animals
        SET is_healthy = ?, emotional_state = ?
        WHERE animal_id = ?
    """, (is_healthy, emotional_state, animal_id))
    conn.commit()
    conn.close()

def assign_vet(animal_id: int, vet_id: int | None):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE animals SET vet_id = ? WHERE animal_id = ?
    """, (vet_id, animal_id))
    conn.commit()
    conn.close()

def delete(animal_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM animals WHERE animal_id = ?", (animal_id,))
    conn.commit()
    conn.close()