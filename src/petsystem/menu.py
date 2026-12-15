from src.petsystem.services import animal_service
from src.petsystem.auth import register, register_vet_ui
from src.petsystem.export.converter import export_animals, import_animals

def show_menu():
    while True:
        print("\n=== Приют для животных ===")
        print("1. Показать всех животных")
        print("2. Добавить животное")
        print("3. Зарегистрировать рабочего по уходу")
        print("4. Зарегистрировать ветеринара")
        print("9. Экспорт животных (json/csv/xml/yaml)")
        print("10. Импорт животных (json/csv/xml/yaml)")
        print("0. Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            try:
                animals = animal_service.list_animals()
                if not animals:
                    print("В приюте пока нет животных.")
                for a in animals:
                    status = "Здоров" if a.is_healthy else "Болен"
                    print(f"ID: {a.animal_id} | {a.name} ({a.species}) | {status}")
            except Exception as e:
                print(f"Ошибка: {e}")

        elif choice == "2":
            name = input("Кличка: ")
            species = input("Вид (Собака/Кошка): ")
            try:
                animal_service.register_animal(
                    name=name,
                    species=species,
                    admission_date="01-09-2026"
                )
                print(f"Животное {name} добавлено!")
            except Exception as e:
                print(f"Ошибка: {e}")

        elif choice == "3":
            register()

        elif choice == "4":
            register_vet_ui()

        elif choice == "9":
            fmt = input("Формат (json/csv/xml/yaml): ").strip().lower()
            try:
                export_animals(fmt, f"exports/animals.{fmt}")
                print(f"Экспорт {fmt.upper()} выполнен: exports/animals.{fmt}")
            except Exception as e:
                print(f"Ошибка: {e}")

        elif choice == "10":
            fmt = input("Формат (json/csv/xml/yaml): ").strip().lower()
            try:
                import_animals(fmt, f"exports/animals.{fmt}")
                print(f"Импорт {fmt.upper()} выполнен")
            except Exception as e:
                print(f"Ошибка: {e}")

        elif choice == "0":
            print("Выход...")
            break
        else:
            print("Неверный ввод, попробуйте снова.")