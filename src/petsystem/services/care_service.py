from src.petsystem.repositories import medical_record_repository as med_repo
from src.petsystem.repositories import care_task_repository as task_repo

def add_medical_record(animal_id: int, disease_name: str, symptoms: str,
                       diagnosis_date: str, treatment: str, vet_id: int):
    med_repo.create(animal_id, disease_name, symptoms, diagnosis_date, treatment, vet_id)

def create_care_task(animal_id: int, employee_id: int, task_type: str,
                     description: str, scheduled_time: str):
    task_repo.create(animal_id, employee_id, task_type, description, scheduled_time, False)