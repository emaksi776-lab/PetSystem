from src.petsystem.database.database import get_connection
from src.petsystem.models.role import Role

def _map(row) -> Role:
    return Role(*row)

def get_all() -> list[Role]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT role_id, name FROM roles")
    rows = cur.fetchall()
    conn.close()
    return [_map(row) for row in rows]

def create(name: str):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO roles(name) VALUES (?)", (name,))
    conn.commit()
    conn.close()