import csv, json, sqlite3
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

class JsonExporter:

    @staticmethod
    def write(filepath: Path, records: list[dict]) -> None:
        if not records:
            return
        filepath.parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as jsonfile:
            json.dump(records, jsonfile, indent=2)

class SqliteExporter:

    @staticmethod
    def write(db_path: Path, table_name: str, records: list[dict]) -> None:
        if not records:
            return
        db_path.parent.mkdir(parents=True, exist_ok=True)
        columns = list(records[0].keys())
        col_sql = ", ".join(f"{col} TEXT" for col in columns)
        placeholders = ", ".join("?" for _ in columns)

        with sqlite3.connect(db_path) as conn:
            conn.execute(f"DROP TABLE IF EXISTS {table_name}")
            conn.execute(f"CREATE TABLE {table_name} ({col_sql})")
            rows = [tuple(r[col] for col in columns) for r in records]
            conn.executemany(f"INSERT INTO {table_name} VALUES ({placeholders})", rows)