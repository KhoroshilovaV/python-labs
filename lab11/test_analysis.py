# test_analysis.py — тесты для лабораторной 11
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analysis import validate_todos, completion_counts, top_users, select_tasks

print("Запуск тестов...")

# 1. Валидация
def check_error(data, msg_part):
    try:
        validate_todos(data)
    except ValueError as e:
        assert msg_part in str(e), f"Ожидали '{msg_part}', получили '{e}'"
        return
    assert False, "Ошибка не обнаружена!"

check_error({"id": 1}, "списком")
check_error([{"id": 1, "userId": 5, "title": "A", "completed": True}, {"id": 1, "userId": 5, "title": "B", "completed": True}], "повторяется")
check_error([{"id": True, "userId": 5, "title": "A", "completed": True}], "'id'")
check_error([{"id": 1, "title": "A", "completed": True}], "userId")
check_error([{"id": 1, "userId": 5, "title": "A", "completed": "false"}], "completed")
validate_todos([]) # Пустой список валиден

# 2. Лидеры
data = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True}
]
assert completion_counts(data) == {5: 2, 10: 2}
assert top_users({5: 2, 10: 2}) == [5, 10]
assert top_users({5: 0, 10: 0}) == []
assert top_users({}) == []
assert top_users({5: 3, 10: 1}) == [5] # Единственный лидер

# 3. Вариант 14 (Незавершенные с длиной названия >= 5)
assert select_tasks(data, 5, 5) == [2]
assert select_tasks(data, 5, 6) == [] # Непустой набор без совпадений (длина "Циклы" = 5)
assert select_tasks(data, 99, 5) == [] # Неизвестный пользователь

# 4. Сохранение JSON
with TemporaryDirectory() as directory:
    path = Path(directory) / "test.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f)
    with open(path, "r", encoding="utf-8") as f:
        loaded = json.load(f)
    assert loaded == data

print("Все проверки пройдены успешно!")
