# test_files.py — тесты для лабораторной 10

from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import read_matrix, selected_sum

print("Запуск тестов...")

# Тест 1: Вариант из задания
with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("1 2\n7 -1\n", encoding="utf-8")
    assert read_matrix(path) == [[7, -1]]

# Тест 2: Проверка вычисления суммы (Вариант 14)
# matrix = [[1, -2, 3], [4, 0, -6]]
# Нечетные столбцы (индексы 1): элементы -2 и 0. Положительных нет -> 0.
assert selected_sum([[1, -2, 3], [4, 0, -6]]) == 0
# Другой пример: [[1, 5, 3], [4, 8, -6]] -> индекс 1: 5 и 8 (оба >0) -> сумма 13
assert selected_sum([[1, 5, 3], [4, 8, -6]]) == 13
assert selected_sum([]) == 0

# Тест 3: Обработка ошибок формата
def check_error(text, expected_msg_part):
    with TemporaryDirectory() as directory:
        path = Path(directory) / "test.txt"
        path.write_text(text, encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError as e:
            assert expected_msg_part in str(e), f"Неверный текст ошибки: {e}"
            return
        except Exception as e:
            assert False, f"Ожидали ValueError, получили {type(e).__name__}"
        assert False, "Ошибка не обнаружена"

# Пустой файл
check_error("", "Файл пуст")
# Заголовок 0 3
check_error("0 3\n1 2 3\n", "должно быть положительным")
# Заголовок 1 2, в строке 1 число
check_error("1 2\n1\n", "Строка 2")
# Заголовок 1 2, в строке 1 буква
check_error("1 2\n1 x\n", "не является целым")
# Заголовок 1 1, две строки данных
check_error("1 1\n1\n2\n", "Ожидалось 1 строк")

# Тест 4: Отсутствие файла
try:
    read_matrix(Path("nonexistent_file.txt"))
    assert False, "Ошибка не обнаружена"
except FileNotFoundError:
    pass

print("Все проверки пройдены успешно!")
