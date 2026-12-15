from src.petsystem.services.auth_service import authenticate
from src.petsystem.services.employee_service import (
    register_caretaker,
    register_vet,
)

def login():
    print("\n=== Авторизация ===")

    login_value = input("Логин: ")
    password_value = input("Пароль: ")

    user = authenticate(login_value, password_value)

    if not user:
        print("\nНеверный логин или пароль")
        return None

    print(f"\nДобро пожаловать, {user.full_name}")
    return user

def register():
    print("\n=== Регистрация рабочего по уходу ===")

    full_name = input("ФИО: ")
    login_value = input("Логин: ")
    password_value = input("Пароль: ")

    try:
        register_caretaker(full_name, login_value, password_value)
        print("\nРабочий успешно создан")
    except Exception as e:
        print(f"\nОшибка: {e}")

def register_vet_ui():
    print("\n=== Регистрация ветеринара ===")

    full_name = input("ФИО: ")
    login_value = input("Логин: ")
    password_value = input("Пароль: ")

    try:
        register_vet(full_name, login_value, password_value)
        print("\nВетеринар создан")
    except Exception as e:
        print(f"\nОшибка: {e}")