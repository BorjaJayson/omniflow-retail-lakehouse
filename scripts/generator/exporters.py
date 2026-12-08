import csv
from pathlib import Path

class CsvExporter:

    @staticmethod
    def write(filepath: Path, records: list[dict]) -> None:
        if not records:
            return
        filepath.parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, "w", newline="", encoding= "utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=list(records[0].keys()))
            writer.writeheader()
            writer.writerows(records)