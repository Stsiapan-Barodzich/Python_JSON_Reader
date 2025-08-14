import json
import xml.etree.ElementTree as ET
from interfaces import Exporter

class JsonExporter(Exporter):
    def export(self, data: list, filename: str) -> None:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

class XmlExporter(Exporter):
    def export(self, data: list, filename: str) -> None:
        root = ET.Element("rooms")
        for room in data:
            room_elem = ET.SubElement(root, "room", id=str(room["id"]), name=room["name"])
            students_elem = ET.SubElement(room_elem, "students")
            for student in room["students"]:
                ET.SubElement(students_elem, "student", id=str(student["id"]), name=student["name"])
        ET.ElementTree(root).write(filename, encoding="utf-8", xml_declaration=True)

class DataExporter:
    def __init__(self):
        self.exporters = {
            "json": JsonExporter(),
            "xml": XmlExporter(),
        }

    def export(self, data: list, format_type: str, filename: str) -> None:
        exporter = self.exporters.get(format_type)
        if not exporter:
            raise ValueError(f"Unsupported format: {format_type}")
        exporter.export(data, filename)