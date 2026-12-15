from src.petsystem.repositories import animal_repository as animal_repo

def register_animal(name, species, breed=None, birth_date=None,
                    admission_date=None, is_healthy=True,
                    emotional_state=None, vet_id=None):
    if not name.strip() or not species.strip():
        raise Exception("Кличка и вид обязательны")
    if not admission_date:
        raise Exception("Дата поступления обязательна")
    animal_repo.create(name, species, breed, birth_date, admission_date,
                       is_healthy, emotional_state, vet_id)

def list_animals():
    return animal_repo.get_all()

def update_state(animal_id, is_healthy, emotional_state):
    if not animal_repo.get_by_id(animal_id):
        raise Exception("Животное не найдено")
    animal_repo.update_state(animal_id, is_healthy, emotional_state)