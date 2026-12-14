from src.petsystem.repositories import animal_repository as animal_repo

def register_animal(name: str, species: str, breed: str = None,
                    birth_date: str = None, admission_date: str = None,
                    vet_id: int = None):
    animal_repo.create(name, species, breed, birth_date, admission_date, True, "спокойное", vet_id)

def list_animals():
    return animal_repo.get_all()