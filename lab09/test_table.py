# test_table.py — тесты для лабораторной 9

from table import row_sums, column_sums, diagonal_pattern, transform

print("Запуск тестов...")

# Базовые тесты
assert row_sums([[1, 2, 3], [4, 5, 6]]) == [6, 15]
assert column_sums([[1, 2, 3], [4, 5, 6]]) == [5, 7, 9]

assert row_sums([[7]]) == [7]
assert column_sums([[7]]) == [7]

assert row_sums([[1], [-1], [0]]) == [1, -1, 0]
assert column_sums([[1], [-1], [0]]) == [0]

# Проверка пустых матриц
assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []

# Проверка узора
expected_pattern = [
    [0, 1, 1],
    [2, 0, 1],
    [2, 2, 0]
]
assert diagonal_pattern(3) == expected_pattern
assert diagonal_pattern(1) == [[0]]

# Проверка преобразования (Вариант 14)
control_matrix = [[-2, 0, 3], [4, -5, 6]]
expected_transform = [[4, 0, 9], [4, -5, 6]]
assert transform(control_matrix) == expected_transform

# Проверка, что исходная матрица не изменилась
assert control_matrix == [[-2, 0, 3], [4, -5, 6]], "Ошибка: исходная матрица была изменена!"

# Дополнительная проверка на независимость (меняем новую — старая не должна меняться)
new_mat = transform(control_matrix)
new_mat[0][0] = 99
assert control_matrix[0][0] == -2, "Ошибка: новая матрица связана со старой!"

print("Все проверки пройдены успешно!")
