from src.petsystem.repositories import medical_record_repository as med_repo
from src.petsystem.repositories import care_task_repository as task_repo
from src.petsystem.repositories import animal_repository as animal_repo
from src.petsystem.repositories import employee_repository as emp_repo

def add_medical_record(animal_id, disease_name, symptoms, diagnosis_date,
                       treatment, vet_id):
    if not disease_name.strip() or not diagnosis_date.strip():
        raise Exception("Болезнь и дата обязательны")
    if not animal_repo.get_by_id(animal_id):
        raise Exception("Животное не найдено")
    if not emp_repo.get_by_id(vet_id):
        raise Exception("Ветеринар не найден")
    med_repo.create(animal_id, disease_name, symptoms, diagnosis_date,
                    treatment, vet_id)

def create_care_task(animal_id, employee_id, task_type, description,
                     scheduled_time):
    if not task_type.strip() or not scheduled_time.strip():
        raise Exception("Тип задачи и время обязательны")
    if not animal_repo.get_by_id(animal_id):
        raise Exception("Животное не найдено")
    if not emp_repo.get_by_id(employee_id):
        raise Exception("Сотрудник не найден")
    task_repo.create(animal_id, employee_id, task_type, description,
                     scheduled_time, False)

def get_pending_tasks():
    return task_repo.get_pending()