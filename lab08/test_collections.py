# test_collections.py — автоматические тесты для лабораторной 8

from collections_lab import (
    word_counts, common_topics, all_topics, 
    totals_by_category, titles_in_category, sorted_category_totals
)

print("Запуск тестов...")

# --- Тест 1: Частоты слов ---
assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
assert word_counts("!!!") == {}
assert word_counts("") == {}

# --- Тест 2: Темы ---
assert common_topics(["python", "sql", "python"], ["sql", "git"]) == ["sql"]
assert all_topics(["python", "sql", "python"], ["sql", "git"]) == ["git", "python", "sql"]
assert common_topics(["python"], []) == []
assert all_topics(["python"], []) == ["python"]

# --- Тест 4: Вариант 14 (Общая проверка на примере из задания) ---
records = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3},
]
# Сохраняем копию для проверки неизменности
records_copy = [record.copy() for record in records]

assert totals_by_category(records) == {"основное": 7, "дополнительное": 2}
assert titles_in_category(records, "основное") == ["A", "C"]
assert titles_in_category(records, "нет такой") == []
assert totals_by_category([]) == {}
assert titles_in_category([], "основное") == []

# Проверка, что записи не изменились
assert records == records_copy, "Ошибка: исходные записи были изменены!"

# --- Тест 5 (Дополнительно): Сортировка ---
# Ожидаем: сначала большие суммы, потом по алфавиту.
# "основное" (7), "дополнительное" (2)
assert sorted_category_totals(records) == [("основное", 7), ("дополнительное", 2)]

print("Все проверки пройдены успешно!")
