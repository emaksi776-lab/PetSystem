from src.petsystem.database.database import get_connection
from src.petsystem.models.employee import Employee

def _map(row) -> Employee:
    return Employee(*row)

def create(full_name, login, password_hash, role_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO employees(full_name, login, password_hash, role_id)
        VALUES (?, ?, ?, ?)
    """, (full_name, login, password_hash, role_id))
    conn.commit()
    conn.close()

def get_by_id(employee_id: int) -> Employee | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT employee_id, full_name, login, password_hash, role_id
        FROM employees
        WHERE employee_id = ?
    """, (employee_id,))
    row = cur.fetchone()
    conn.close()
    return _map(row) if row else None

def get_by_login(login: str) -> Employee | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT employee_id, full_name, login, password_hash, role_id
        FROM employees
        WHERE login = ?
    """, (login,))
    row = cur.fetchone()
    conn.close()
    return _map(row) if row else None

def get_all() -> list[Employee]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT employee_id, full_name, login, password_hash, role_id
        FROM employees
        ORDER BY employee_id
    """)
    rows = cur.fetchall()
    conn.close()
    return [_map(row) for row in rows]

def update_role(employee_id: int, role_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE employees SET role_id = ? WHERE employee_id = ?
    """, (role_id, employee_id))
    conn.commit()
    conn.close()

def delete(employee_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM employees WHERE employee_id = ?", (employee_id,))
    conn.commit()
    conn.close()