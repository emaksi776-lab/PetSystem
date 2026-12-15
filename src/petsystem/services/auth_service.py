from src.petsystem.repositories import employee_repository as emp_repo

def authenticate(login: str, password_hash: str):
    emp = emp_repo.get_by_login(login)
    if not emp or emp.password_hash != password_hash:
        return None
    return emp

def register_caretaker(full_name: str, login: str, password_hash: str):
    emp_repo.create(full_name, login, password_hash, role_id=2)

def register_vet(full_name: str, login: str, password_hash: str):
    emp_repo.create(full_name, login, password_hash, role_id=3)

def create_default_admin():
    emp_repo.create("Главный Админ", "admin", "123", role_id=1)