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

def get_pending() -> list[CareTask]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT task_id, animal_id, employee_id, task_type,
               description, scheduled_time, is_done
        FROM care_tasks WHERE is_done = 0
        ORDER BY scheduled_time
    """)
    rows = cur.fetchall()
    conn.close()
    return [_map(r) for r in rows]