from src.petsystem.database.database import get_connection
from src.petsystem.models.medical_record import MedicalRecord

def _map(row) -> MedicalRecord:
    return MedicalRecord(*row)

def create(animal_id, disease_name, symptoms, diagnosis_date, treatment, vet_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO medical_records(animal_id, disease_name, symptoms, diagnosis_date, treatment, vet_id)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (animal_id, disease_name, symptoms, diagnosis_date, treatment, vet_id))
    conn.commit()
    conn.close()