from dataclasses import dataclass

@dataclass
class CareTask:
    task_id: int
    animal_id: int
    employee_id: int
    task_type: str
    description: str | None
    scheduled_time: str
    is_done: bool
    animal_name: str | None = None
    employee_name: str | None = None