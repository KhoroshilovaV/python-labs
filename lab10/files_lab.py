# files_lab.py — чтение матрицы и вычисление суммы по варианту

def read_matrix(path):
    """
    Читает матрицу из файла.
    Выбрасывает ValueError при ошибке формата.
    """
    try:
        with open(path, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл {path} не найден")
    except OSError as e:
        raise OSError(f"Ошибка доступа к файлу: {e}")

    # Убираем пустые строки в конце файла, если они есть (один перевод строки допустим)
    while lines and lines[-1].strip() == "":
        lines.pop()
    
    if not lines:
        raise ValueError("Файл пуст")

    # Читаем заголовок
    header = lines[0].split()
    if len(header) != 2:
        raise ValueError("Строка 1: ожидалось два числа (строки и столбцы)")
    
    try:
        rows = int(header[0])
        cols = int(header[1])
    except ValueError:
        raise ValueError("Строка 1: заголовок должен содержать целые числа")
    
    if rows <= 0 or cols <= 0:
        raise ValueError("Строка 1: количество строк и столбцов должно быть положительным")

    # Проверка на лишние строки
    if len(lines) - 1 != rows:
        raise ValueError(f"Ожидалось {rows} строк данных, но найдено {len(lines) - 1}")

    matrix = []
    for i in range(1, len(lines)):
        line_num = i + 1  # Номер строки для сообщения об ошибке (1-based)
        parts = lines[i].split()
        if len(parts) != cols:
            raise ValueError(f"Строка {line_num}: ожидалось {cols} чисел, найдено {len(parts)}")
        
        row = []
        for part in parts:
            try:
                row.append(int(part))
            except ValueError:
                raise ValueError(f"Строка {line_num}: элемент '{part}' не является целым числом")
        matrix.append(row)
        
    return matrix

def selected_sum(matrix):
    """
    Вариант 14: сумма положительных элементов с нечетным индексом столбца.
    """
    if not matrix:
        return 0
        
    total = 0
    for row in matrix:
        for col_idx in range(len(row)):
            # Проверяем нечетный индекс столбца (1, 3, 5...) и положительное значение
            if col_idx % 2 != 0 and row[col_idx] > 0:
                total += row[col_idx]
    return total
