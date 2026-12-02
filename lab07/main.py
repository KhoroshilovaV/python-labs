# main.py — точка входа для демонстрации функций
import functions

def main():
    print("--- Задание 1: Сумма цифр ---")
    num = int(input("Введите целое число: "))
    print(f"Сумма цифр: {functions.sum_digits(num)}")

    print("\n--- Задание 2: Среднее ---")
    text_nums = input("Введите числа через пробел: ")
    numbers = []
    if text_nums.strip() != "":
        for part in text_nums.split():
            numbers.append(int(part))
    
    avg = functions.average(numbers)
    if avg is None:
        print("Нет данных")
    else:
        print(f"Среднее: {avg:.2f}")

    print("\n--- Задание 3: Нормализация текста ---")
    raw_text = input("Введите произвольный текст: ")
    print(f"Нормализованный текст: '{functions.normalize_text(raw_text)}'")

    print("\n--- Задание 4: Вариант 14 (Кратность) ---")
    threshold = int(input("Введите порог (целое >= 0): "))
    # Используем numbers, введенные во втором задании, 
    # или пустой список, если там ничего не вводили.
    selected = functions.select_numbers(numbers, threshold)
    print(f"Исходный список: {numbers}")
    print(f"Отобранные числа: {selected}")

if __name__ == "__main__":
    main()
