# test_functions.py — автоматические проверки функций

from functions import average, normalize_text, sum_digits, select_numbers

print("Запуск проверок...")

# --- Базовые проверки из задания ---
assert sum_digits(0) == 0, "Ошибка: sum_digits(0)"
assert sum_digits(507) == 12, "Ошибка: sum_digits(507)"
assert sum_digits(-507) == 12, "Ошибка: sum_digits(-507)"

assert average([]) is None, "Ошибка: average([]) должно быть None"
assert average([2, 4, 6]) == 4, "Ошибка: average([2, 4, 6])"
# Для проверки дробного среднего используем допустимую погрешность
assert abs(average([1, 2]) - 1.5) < 1e-9, "Ошибка: average([1, 2])"

assert normalize_text("  ПРИВЕТ   Мир  ") == "привет мир", "Ошибка normalize_text"
assert normalize_text("   ") == "", "Ошибка normalize_text(пусто)"

# --- Проверки варианта 14 (Кратно threshold + 1) ---
# Вход: [-5, 0, 2, 5], порог 2 -> делитель 2+1=3. Кратны 3: 0 (0%3==0). 
# 5 не кратно 3, -5 не кратно 3, 2 не кратно 3.
assert select_numbers([-5, 0, 2, 5], 2) == [0], "Ошибка: вариант 14, пример 1"

# Свой пример с совпадениями
# Порог 4 -> делитель 5. Числа: 10, 15, 7, 20, -5, 0. Все кратны 5 (кроме 7).
numbers = [10, 15, 7, 20, -5, 0]
original_copy = numbers.copy()
expected = [10, 15, 20, -5, 0]
assert select_numbers(numbers, 4) == expected, "Ошибка: вариант 14, пример 2"
# Проверка, что исходный список не изменился
assert numbers == original_copy, "Ошибка: исходный список был изменен!"

# Пустой список
assert select_numbers([], 5) == [], "Ошибка: пустой список"

# Повторы подходящих значений
assert select_numbers([3, 6, 3, 4], 2) == [3, 6, 3], "Ошибка: повторы"

print("Все проверки пройдены успешно!")
