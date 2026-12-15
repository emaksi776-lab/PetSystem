from src.petsystem.repositories import employee_repository as emp_repo
from src.petsystem.services import employee_service
from src.petsystem.repositories import role_repository as role_repo

def authenticate(login: str, password_hash: str):
    if not login or not login.strip():
        return None
    emp = emp_repo.get_by_login(login)
    if not emp or emp.password_hash != password_hash:
        return None
    return emp

def create_default_admin():
    for e in emp_repo.get_all():
        if e.login == "admin":
            return
    employee_service.register_employee("Главный Админ", "admin", "123",
                                       employee_service.ADMIN_ROLE_ID)

def ensure_default_roles():
    existing = {r.name for r in role_repo.get_all()}
    for name in ("Администратор", "Рабочий по уходу", "Ветеринар"):
        if name not in existing:
            role_repo.create(name)