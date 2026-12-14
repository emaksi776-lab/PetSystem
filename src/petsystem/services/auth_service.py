from src.petsystem.repositories import employee_repository as emp_repo

def login(login_str: str, password_hash: str):
    emp = emp_repo.get_by_login(login_str)
    if not emp or emp.password_hash != password_hash:
        return None
    return emp