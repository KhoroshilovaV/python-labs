# main.py — основная программа

from pathlib import Path
from files_lab import read_matrix, selected_sum
from table import row_sums, column_sums

def read_positive_integer():
    """Надежный ввод целого числа больше нуля."""
    while True:
        text = input("Введите положительное целое число: ")
        try:
            number = int(text)
            if number <= 0:
                print("Ошибка: число должно быть больше нуля.")
            else:
                return number
        except ValueError:
            print("Ошибка: нужно ввести целое число.")

def main():
    # Задание 1: Демонстрация надежного ввода
    print("--- Задание 1: Надежный ввод ---")
    user_num = read_positive_integer()
    print(f"Вы ввели: {user_num}\n")

    # Задание 2 и 3: Чтение и запись отчета
    print("--- Задание 2 и 3: Работа с файлами ---")
    
    # Указываем путь к файлу matrix.txt рядом со скриптом
    folder = Path(__file__).resolve().parent
    source_path = folder / "matrix.txt"
    report_path = folder / "report.txt"

    try:
        # Читаем матрицу (и проверяем все данные)
        matrix = read_matrix(source_path)
        print(f"Матрица успешно прочитана: {matrix}")

        # Выполняем расчеты
        r_sums = row_sums(matrix)
        c_sums = column_sums(matrix)
        var_sum = selected_sum(matrix)

        # Формируем текст отчета
        report_lines = []
        report_lines.append("Суммы строк: " + " ".join(map(str, r_sums)))
        report_lines.append("Суммы столбцов: " + " ".join(map(str, c_sums)))
        report_lines.append(f"Результат варианта: {var_sum}")

        # Запись отчета ТОЛЬКО после успешной проверки всего ввода
        with open(report_path, "w", encoding="utf-8") as file:
            file.write("\n".join(report_lines) + "\n")
        
        print("Отчет успешно записан в report.txt!")

    except FileNotFoundError:
        print(f"Ошибка: Файл {source_path.name} не найден. Убедитесь, что он лежит в папке с программой.")
    except PermissionError:
        print("Ошибка: Нет прав на чтение или запись файла.")
    except UnicodeDecodeError:
        print("Ошибка: Файл имеет неправильную кодировку (ожидается UTF-8).")
    except ValueError as e:
        print(f"Ошибка формата данных: {e}")
    except Exception as e:
        print(f"Неизвестная ошибка: {e}")

if __name__ == "__main__":
    main()
