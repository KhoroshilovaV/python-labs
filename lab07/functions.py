# functions.py — модуль с функциями

def sum_digits(number):
    """Возвращает сумму цифр модуля числа."""
    number = abs(number)
    total = 0
    while number > 0:
        total += number % 10
        number = number // 10
    return total

def average(numbers):
    """Возвращает среднее или None, если список пуст."""
    if len(numbers) == 0:
        return None
    return sum(numbers) / len(numbers)

def normalize_text(text):
    """Убирает лишние пробелы по краям и внутри, приводит к нижнему регистру."""
    return " ".join(text.lower().split())

def select_numbers(numbers, threshold):
    """
    Возвращает новый список чисел, кратных (threshold + 1).
    Исходный список не изменяется.
    """
    result = []
    divisor = threshold + 1
    for num in numbers:
        if num % divisor == 0:
            result.append(num)
    return result
