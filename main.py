import argparse
import sys
from data_loader import DataLoader
from data_combiner import DataCombiner
from exporters import DataExporter

def parse_args():
    parser = argparse.ArgumentParser(description="Combines data about rooms and students.")
    parser.add_argument("rooms_file", help="Path to rooms JSON file")
    parser.add_argument("students_file", help="Path to students JSON file")
    parser.add_argument("--format", default="json", choices=["json", "xml"], help="Output format (json or xml)")
    parser.add_argument("--output", default="output.json", help="Output file name")
    return parser.parse_args()

def main():
    try:
        args = parse_args()
        loader = DataLoader()
        rooms = loader.load_json(args.rooms_file)
        students = loader.load_json(args.students_file)
        combiner = DataCombiner()
        combined_data = combiner.combine(rooms, students)
        exporter = DataExporter()
        exporter.export(combined_data, args.format, args.output)
        print(f"Data exported to {args.output} in {args.format.upper()} format.")
    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()