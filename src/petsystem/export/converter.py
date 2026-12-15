import os
from src.petsystem.export import json_export, csv_export, xml_export, yaml_export

EXPORTERS = {
    "json": json_export.export_animals_json,
    "csv": csv_export.export_animals_csv,
    "xml": xml_export.export_animals_xml,
    "yaml": yaml_export.export_animals_yaml,
}

IMPORTERS = {
    "json": json_export.import_animals_json,
    "csv": csv_export.import_animals_csv,
    "xml": xml_export.import_animals_xml,
    "yaml": yaml_export.import_animals_yaml,
}

def export_animals(fmt, path):
    fmt = fmt.lower()
    if fmt not in EXPORTERS:
        raise Exception(f"Неизвестный формат: {fmt}")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    EXPORTERS[fmt](path)

def import_animals(fmt, path):
    fmt = fmt.lower()
    if fmt not in IMPORTERS:
        raise Exception(f"Неизвестный формат: {fmt}")
    IMPORTERS[fmt](path)