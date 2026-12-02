# main.py — диалог с пользователем для работы с матрицами
from table import row_sums, column_sums, diagonal_pattern, transform

def main():
    print("--- Ввод матрицы ---")
    rows = int(input("Количество строк: "))
    columns = int(input("Количество столбцов: "))
    
    matrix = []
    for i in range(rows):
        while True:
            line = input(f"Строка {i+1} (введите {columns} чисел через пробел): ")
            row = [int(x) for x in line.split()]
            if len(row) == columns:
                matrix.append(row)
                break
            else:
                print(f"Ошибка: нужно ровно {columns} чисел. Попробуйте еще раз.")

    print(f"\nИсходная матрица: {matrix}")
    print(f"Суммы строк: {row_sums(matrix)}")
    print(f"Суммы столбцов: {column_sums(matrix)}")
    
    print("\n--- Вариант 14: Преобразование ---")
    new_matrix = transform(matrix)
    print(f"Новая матрица: {new_matrix}")

    print("\n--- Диагональный узор ---")
    size = int(input("Введите размер для узора (>= 1): "))
    if size < 1:
        print("Ошибка: размер должен быть >= 1")
    else:
        pattern = diagonal_pattern(size)
        for row in pattern:
            print(" ".join(str(x) for x in row))

if __name__ == "__main__":
    main()
