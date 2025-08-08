import json
import argparse
import xml.etree.ElementTree as ET

def load_json(filename):
    # Loads JSON files
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        raise FileNotFoundError(f"File {filename} not found")
    except json.JSONDecodeError:
        raise ValueError(f"Invalid JSON format in file {filename}")

def combine_data(rooms, students) -> list[dict[str, list]]:
    # Combines data about rooms and students
    rooms_dict = {room["id"]: {**room, "students": []} for room in rooms}
    for student in students:
        room_id = student.get("room")
        if room_id in rooms_dict:
            rooms_dict[room_id]["students"].append(student)
    return list(rooms_dict.values())

def export_json(data, filename) -> None:
    # Exports data to a JSON file
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def export_xml(data, filename) -> None:
    # Exports data to an XML file
    root = ET.Element("rooms")
    for room in data:
        room_elem = ET.SubElement(root, "room", id=str(room["id"]), name=room["name"])
        students_elem = ET.SubElement(room_elem, "students")
        for student in room["students"]:
            ET.SubElement(students_elem, "student", id=str(student["id"]), name=student["name"])
    tree = ET.ElementTree(root)
    tree.write(filename, encoding="utf-8", xml_declaration=True)


exporters = {
    # Dictionary of exporters
    "json": export_json,
    "xml": export_xml,
}

def export_data(data, format_type, output_file):
    exporter = exporters.get(format_type)
    if not exporter:
        raise ValueError(f"Unsupported format: {format_type}")
    exporter(data, output_file)

def parse_args():
    # Parses CL arguments
    parser = argparse.ArgumentParser(description="Combines data about rooms and students.")
    parser.add_argument("rooms_file", help="Path to rooms.json file")
    parser.add_argument("students_file", help="Path to students.json file")
    parser.add_argument("--format", default="json", help="Output format")
    parser.add_argument("--output", default="output.json", help="Output file name")
    return parser.parse_args()

def process_data(rooms_file, students_file) -> list[dict[str, list]]:
    # Loads and combines data
    rooms = load_json(rooms_file)
    students = load_json(students_file)
    return combine_data(rooms, students)

def main():
    try:
        args = parse_args()
        combined_data = process_data(args.rooms_file, args.students_file)
        export_data(combined_data, args.format, args.output)
        print(f"Data exported to {args.output} in {args.format.upper()} format.")
    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}")
        exit(1)

if __name__ == "__main__":
    main()