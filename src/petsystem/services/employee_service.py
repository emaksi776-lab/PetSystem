from src.petsystem.repositories import employee_repository as emp_repo

def register_employee(full_name: str, login: str, password_hash: str, role_id: int):
    emp_repo.create(full_name, login, password_hash, role_id)