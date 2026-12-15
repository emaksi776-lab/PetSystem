from src.petsystem.repositories import employee_repository as emp_repo

CARE_ROLE_ID = 2
VET_ROLE_ID = 3
ADMIN_ROLE_ID = 1

def register_employee(full_name: str, login: str, password_hash: str, role_id: int):
    if not full_name or not full_name.strip():
        raise Exception("ФИО не может быть пустым")
    if not login or not login.strip():
        raise Exception("Логин не может быть пустым")
    if not password_hash or not password_hash.strip():
        raise Exception("Пароль не может быть пустым")

    for e in emp_repo.get_all():
        if e.login.lower() == login.lower():
            raise Exception("Сотрудник с таким логином уже существует")

    emp_repo.create(full_name, login, password_hash, role_id)

def register_caretaker(full_name: str, login: str, password_hash: str):
    register_employee(full_name, login, password_hash, CARE_ROLE_ID)

def register_vet(full_name: str, login: str, password_hash: str):
    register_employee(full_name, login, password_hash, VET_ROLE_ID)

def list_employees():
    return emp_repo.get_all()

def change_role(admin_id: int, employee_id: int, role_id: int):
    admin = emp_repo.get_by_id(admin_id)
    if not admin or admin.role_id != ADMIN_ROLE_ID:
        raise Exception("Только администратор может менять роли")
    target = emp_repo.get_by_id(employee_id)
    if not target:
        raise Exception("Сотрудник не найден")
    emp_repo.update_role(employee_id, role_id)