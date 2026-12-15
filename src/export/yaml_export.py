import yaml
from src.petsystem.repositories import animal_repository
from src.petsystem.repositories import medical_record_repository

def export_animals_yaml(path):
    data = []
    for a in animal_repository.get_all():
        data.append({
            "animal_id": a.animal_id,
            "name": a.name,
            "species": a.species,
            "breed": a.breed,
            "birth_date": a.birth_date,
            "admission_date": a.admission_date,
            "is_healthy": a.is_healthy,
            "emotional_state": a.emotional_state,
            "vet_id": a.vet_id,
            "medical_records": [
                {
                    "record_id": r.record_id,
                    "disease_name": r.disease_name,
                    "symptoms": r.symptoms,
                    "diagnosis_date": r.diagnosis_date,
                    "treatment": r.treatment,
                }
                for r in medical_record_repository.get_by_animal(a.animal_id)
            ],
        })
    with open(path, "w", encoding="utf-8") as f:
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=False)

def import_animals_yaml(path):
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    for d in data:
        animal_repository.create(
            d["name"], d["species"], d.get("breed"),
            d.get("birth_date"), d["admission_date"],
            bool(d["is_healthy"]), d.get("emotional_state"), d.get("vet_id"),
        )