from src.petsystem.database.database import init_db
from src.petsystem.services.auth_service import (
    ensure_default_roles,
    create_default_admin,
)
from src.petsystem.menu import show_menu
from src.petsystem.auth import login

def main():
    init_db()
    ensure_default_roles()
    create_default_admin()

    user = login()
    if user:
        show_menu()

if __name__ == "__main__":
    main()