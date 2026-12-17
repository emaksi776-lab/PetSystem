from src.petsystem.services import animal_service, care_service
from src.petsystem.auth import register, register_vet_ui
from src.petsystem.export.converter import export_animals, import_animals

from pathlib import Path

OUT_DIR = Path(__file__).resolve().parents[2] / "out"

def show_menu():
    while True:
        print("\n=== Приют ===")
        print("1. Показать животных")
        print("2. Добавить животное")
        print("3. Добавить рабочего")
        print("4. Добавить ветеринара")
        print("5. Обновить состояние")
        print("6. Медзапись")
        print("7. Задача по уходу")
        print("8. Невыполненные задачи")
        print("9. Экспорт (json/csv/xml/yaml)")
        print("10. Импорт (json/csv/xml/yaml)")
        print("0. Выход")

        c = input("Выбор: ").strip()
        try:
            if c == "1":
                for a in animal_service.list_animals():
                    print(f"{a.animal_id} | {a.name} ({a.species}) | "
                          f"{'Здоров' if a.is_healthy else 'Болен'} | "
                          f"{a.emotional_state or '-'}")

            elif c == "2":
                vet_text = input("ID ветеринара (Enter — нет): ").strip()
                vet_id = int(vet_text) if vet_text else None
                animal_service.register_animal(
                    input("Кличка: "), input("Вид: "),
                    input("Порода: ") or None, input("Дата рождения: ") or None,
                    input("Дата поступления: "),
                    input("Здоров (да/нет): ").lower() == "да",
                    input("Эмоции: ") or None,
                    vet_id,
                )
                print("Добавлено")

            elif c == "3":
                register()

            elif c == "4":
                register_vet_ui()

            elif c == "5":
                animal_service.update_state(
                    int(input("ID: ")),
                    input("Здоров (да/нет): ").lower() == "да",
                    input("Эмоции: ") or None
                )
                print("Обновлено")

            elif c == "6":
                care_service.add_medical_record(
                    int(input("ID животного: ")),
                    input("Болезнь: "),
                    input("Симптомы: ") or None,
                    input("Дата: "),
                    input("Лечение: ") or None,
                    int(input("ID ветеринара: "))
                )
                print("Запись добавлена")

            elif c == "7":
                care_service.create_care_task(
                    int(input("ID животного: ")),
                    int(input("ID сотрудника: ")),
                    input("Тип (кормление/лекарство): "),
                    input("Описание: ") or None,
                    input("Время: ")
                )
                print("Задача создана")

            elif c == "8":
                for t in care_service.get_pending_tasks():
                    print(f"ID: {t.task_id} | Животное: {t.animal_id} | "
                          f"{t.task_type} | {t.scheduled_time}")

            elif c == "9":
                fmt = input("Формат (json/csv/xml/yaml): ").strip().lower()
                export_animals(fmt, str(OUT_DIR / f"animals.{fmt}"))
                print(f"Экспорт {fmt} готов")


            elif c == "10":
                fmt = input("Формат (json/csv/xml/yaml): ").strip().lower()
                import_animals(fmt, str(OUT_DIR / f"animals.{fmt}"))
                print(f"Импорт {fmt} готов")

            elif c == "0":
                break

        except Exception as e:
            print(f"Ошибка: {e}")