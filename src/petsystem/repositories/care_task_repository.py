from src.petsystem.database.database import get_connection
from src.petsystem.models.care_task import CareTask

def _map(row) -> CareTask:
    return CareTask(*row)

def create(animal_id, employee_id, task_type, description, scheduled_time, is_done):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO care_tasks(animal_id, employee_id, task_type,
                               description, scheduled_time, is_done)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (animal_id, employee_id, task_type, description, scheduled_time, is_done))
    conn.commit()
    conn.close()

def get_by_id(task_id: int) -> CareTask | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT task_id, animal_id, employee_id, task_type,
               description, scheduled_time, is_done
        FROM care_tasks
        WHERE task_id = ?
    """, (task_id,))
    row = cur.fetchone()
    conn.close()
    return _map(row) if row else None

def get_by_animal(animal_id: int) -> list[CareTask]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT task_id, animal_id, employee_id, task_type,
               description, scheduled_time, is_done
        FROM care_tasks
        WHERE animal_id = ?
        ORDER BY scheduled_time
    """, (animal_id,))
    rows = cur.fetchall()
    conn.close()
    return [_map(row) for row in rows]

def get_pending() -> list[CareTask]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT task_id, animal_id, employee_id, task_type,
               description, scheduled_time, is_done
        FROM care_tasks
        WHERE is_done = 0
        ORDER BY scheduled_time
    """)
    rows = cur.fetchall()
    conn.close()
    return [_map(row) for row in rows]

def mark_done(task_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE care_tasks SET is_done = 1 WHERE task_id = ?", (task_id,))
    conn.commit()
    conn.close()

def delete(task_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM care_tasks WHERE task_id = ?", (task_id,))
    conn.commit()
    conn.close()