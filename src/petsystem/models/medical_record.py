from dataclasses import dataclass

@dataclass
class MedicalRecord:
    record_id: int
    animal_id: int
    disease_name: str
    symptoms: str | None
    diagnosis_date: str
    treatment: str | None
    vet_id: int | None
    vet_name: str | None = None