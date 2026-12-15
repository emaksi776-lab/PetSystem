from dataclasses import dataclass

@dataclass
class Animal:
    animal_id: int
    name: str
    species: str
    breed: str | None
    birth_date: str | None
    admission_date: str
    is_healthy: bool
    emotional_state: str | None
    vet_id: int | None

    vet_full_name: str | None = None
    owner_full_name: str | None = None