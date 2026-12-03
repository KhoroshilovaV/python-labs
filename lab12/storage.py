# storage.py — работа с файлами (модуль чтения/записи)
import json
from pathlib import Path
from logic import validate_records

def load_records(path):
    """Загружает записи из файла. Если файла нет — возвращает пустой список."""
    file_path = Path(path)
    if not file_path.exists():
        return []
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    validate_records(data)
    return data

def save_records(path, records):
    """Сохраняет записи в файл."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)
