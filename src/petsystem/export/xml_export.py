import xml.etree.ElementTree as ET
from src.petsystem.repositories import animal_repository
from src.petsystem.repositories import medical_record_repository

def export_animals_xml(path):
    root = ET.Element("animals")
    for a in animal_repository.get_all():
        el = ET.SubElement(root, "animal", {"id": str(a.animal_id)})
        ET.SubElement(el, "name").text = a.name
        ET.SubElement(el, "species").text = a.species
        ET.SubElement(el, "breed").text = a.breed or ""
        ET.SubElement(el, "birthDate").text = a.birth_date or ""
        ET.SubElement(el, "admissionDate").text = a.admission_date
        ET.SubElement(el, "isHealthy").text = str(a.is_healthy).lower()
        ET.SubElement(el, "emotionalState").text = a.emotional_state or ""
        ET.SubElement(el, "vetId").text = (
            str(a.vet_id) if a.vet_id is not None else ""
        )
        records_el = ET.SubElement(el, "medicalRecords")
        for r in medical_record_repository.get_by_animal(a.animal_id):
            rec = ET.SubElement(records_el, "record", {"id": str(r.record_id)})
            ET.SubElement(rec, "disease").text = r.disease_name
            ET.SubElement(rec, "symptoms").text = r.symptoms or ""
            ET.SubElement(rec, "diagnosisDate").text = r.diagnosis_date
            ET.SubElement(rec, "treatment").text = r.treatment or ""
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(path, encoding="utf-8", xml_declaration=True)

def import_animals_xml(path):
    root = ET.parse(path).getroot()
    for el in root.findall("animal"):
        vet_id = el.findtext("vetId")
        animal_repository.create(
            el.findtext("name"), el.findtext("species"),
            el.findtext("breed") or None,
            el.findtext("birthDate") or None,
            el.findtext("admissionDate"),
            (el.findtext("isHealthy") or "false").lower() == "true",
            el.findtext("emotionalState") or None,
            int(vet_id) if vet_id else None,
        )