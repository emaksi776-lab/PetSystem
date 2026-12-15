from src.petsystem.repositories import medical_record_repository as med_repo
from src.petsystem.repositories import care_task_repository as task_repo
from src.petsystem.repositories import animal_repository as animal_repo
from src.petsystem.repositories import employee_repository as emp_repo

VET_ROLE_ID = 3

def add_medical_record(animal_id: int, disease_name: str, symptoms: str | None,
                       diagnosis_date: str, treatment: str | None, vet_id: int):
    if not disease_name or not disease_name.strip():
        raise Exception("Название болезни не может быть пустым")
    if not diagnosis_date:
        raise Exception("Дата диагноза не может быть пустой")

    if not animal_repo.get_by_id(animal_id):
        raise Exception("Животное не найдено")

    vet = emp_repo.get_by_id(vet_id)
    if not vet:
        raise Exception("Ветеринар не найден")
    if vet.role_id != VET_ROLE_ID:
        raise Exception("Только ветеринар может добавлять медицинские записи")

    med_repo.create(animal_id, disease_name, symptoms, diagnosis_date, treatment, vet_id)

def get_animal_records(animal_id: int):
    return med_repo.get_by_animal(animal_id)

def create_care_task(animal_id: int, employee_id: int, task_type: str,
                     description: str | None, scheduled_time: str):
    if not task_type or not task_type.strip():
        raise Exception("Тип задачи не может быть пустым")
    if not scheduled_time:
        raise Exception("Время выполнения не может быть пустым")

    if not animal_repo.get_by_id(animal_id):
        raise Exception("Животное не найдено")
    if not emp_repo.get_by_id(employee_id):
        raise Exception("Сотрудник не найден")

    task_repo.create(animal_id, employee_id, task_type, description, scheduled_time, False)

def mark_task_done(task_id: int):
    task = task_repo.get_by_id(task_id)
    if not task:
        raise Exception("Задача не найдена")
    task_repo.mark_done(task_id)

def get_pending_tasks():
    return task_repo.get_pending()