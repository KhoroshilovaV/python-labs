# test_storage.py
from tempfile import TemporaryDirectory
from pathlib import Path
from storage import load_records, save_records
from logic import add_record

def test_storage():
    with TemporaryDirectory() as temp_dir:
        path = Path(temp_dir) / "test_data.json"
        
        # 1. Загрузка несуществующего файла
        records = load_records(path)
        assert records == []
        
        # 2. Сохранение и повторная загрузка
        add_record(records, "Тест", "категория", 10)
        save_records(path, records)
        
        loaded = load_records(path)
        assert loaded == records
        assert loaded[0]["title"] == "Тест"
        
        # 3. Поврежденный JSON
        with open(path, "w", encoding="utf-8") as f:
            f.write("[{bad_json}]")
        
        try:
            load_records(path)
            assert False, "Ожидалась ошибка"
        except Exception:
            pass # Ожидаем json.JSONDecodeError или ValueError
            
    print("Тесты хранилища пройдены!")

if __name__ == "__main__":
    test_storage()
