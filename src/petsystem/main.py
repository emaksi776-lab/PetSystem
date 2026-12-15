from src.petsystem.database.database import init_db
from src.petsystem.repositories import role_repository as role_repo
from src.petsystem.services.auth_service import create_default_admin
from src.petsystem.menu import show_menu
from src.petsystem.auth import login

def main():
    init_db()

    if not role_repo.get_all():
        role_repo.create("Администратор")
        role_repo.create("Рабочий по уходу")
        role_repo.create("Ветеринар")
        create_default_admin()

    user = login()

    if user:
        show_menu()

if __name__ == "__main__":
    main()