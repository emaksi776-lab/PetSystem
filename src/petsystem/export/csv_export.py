import csv
from src.petsystem.repositories import animal_repository
from src.petsystem.repositories import medical_record_repository

FIELDS = ["animal_id", "name", "species", "breed", "birth_date",
          "admission_date", "is_healthy", "emotional_state", "vet_id",
          "medical_records"]

def export_animals_csv(path):
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(FIELDS)
        for a in animal_repository.get_all():
            records = medical_record_repository.get_by_animal(a.animal_id)
            records_str = "; ".join(
                f"{r.disease_name} ({r.symptoms or 'без симптомов'})"
                for r in records
            )
            writer.writerow([
                a.animal_id, a.name, a.species, a.breed or "",
                a.birth_date or "", a.admission_date, a.is_healthy,
                a.emotional_state or "",
                a.vet_id if a.vet_id is not None else "",
                records_str,
            ])

def import_animals_csv(path):
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter=";")
        for row in reader:
            animal_repository.create(
                row["name"], row["species"], row["breed"] or None,
                row["birth_date"] or None, row["admission_date"],
                row["is_healthy"].strip().lower() == "true",
                row["emotional_state"] or None,
                int(row["vet_id"]) if row["vet_id"] else None,
            )