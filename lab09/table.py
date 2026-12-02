# table.py — функции для работы с вложенными списками (матрицами)

def row_sums(matrix):
    """Возвращает список сумм строк."""
    if not matrix:
        return []
    result = []
    for row in matrix:
        result.append(sum(row))
    return result

def column_sums(matrix):
    """Возвращает список сумм столбцов."""
    if not matrix:
        return []
    columns_count = len(matrix[0])
    result = []
    # Идем по столбцам (внешний цикл), затем по строкам (внутренний)
    for col in range(columns_count):
        col_sum = 0
        for row in matrix:
            col_sum += row[col]
        result.append(col_sum)
    return result

def diagonal_pattern(size):
    """Создает квадратную матрицу с узором: 0 на диагонали, 1 выше, 2 ниже."""
    if size < 1:
        return []
    matrix = []
    for r in range(size):
        row = []
        for c in range(size):
            if r == c:
                row.append(0)
            elif r < c:
                row.append(1)
            else:
                row.append(2)
        matrix.append(row)
    return matrix

def transform(matrix):
    """Вариант 14: элементы от -2 до 3 включительно возвести в квадрат."""
    if not matrix:
        return []
    
    new_matrix = []
    for row in matrix:
        new_row = []
        for value in row:
            if -2 <= value <= 3:
                new_row.append(value ** 2)
            else:
                new_row.append(value) # Остальные оставляем как есть
        new_matrix.append(new_row)
    return new_matrix
