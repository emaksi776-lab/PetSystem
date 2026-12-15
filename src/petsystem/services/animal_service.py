from src.petsystem.repositories import animal_repository as animal_repo
from src.petsystem.repositories import employee_repository as emp_repo

VET_ROLE_ID = 3

def register_animal(name: str, species: str, breed: str | None = None,
                    birth_date: str | None = None, admission_date: str | None = None,
                    is_healthy: bool = True, emotional_state: str | None = "спокойное",
                    vet_id: int | None = None):
    if not name or not name.strip():
        raise Exception("Имя животного не может быть пустым")
    if not species or not species.strip():
        raise Exception("Вид животного не может быть пустым")
    if not admission_date:
        raise Exception("Дата поступления не может быть пустой")
    animal_repo.create(name, species, breed, birth_date, admission_date,
                       is_healthy, emotional_state, vet_id)

def list_animals():
    return animal_repo.get_all()

def get_animal(animal_id: int):
    animal = animal_repo.get_by_id(animal_id)
    if not animal:
        raise Exception("Животное не найдено")
    return animal

def update_state(animal_id: int, is_healthy: bool, emotional_state: str | None):
    get_animal(animal_id)
    animal_repo.update_state(animal_id, is_healthy, emotional_state)

def assign_vet(animal_id: int, vet_id: int | None):
    get_animal(animal_id)
    if vet_id is not None:
        vet = emp_repo.get_by_id(vet_id)
        if not vet:
            raise Exception("Ветеринар не найден")
        if vet.role_id != VET_ROLE_ID:
            raise Exception("Пользователь не является ветеринаром")
    animal_repo.assign_vet(animal_id, vet_id)