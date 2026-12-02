# unique.py — удаление повторов с сохранением порядка (без set)

text = input("Введите целые числа через пробел: ")
numbers = []

for part in text.split():
    numbers.append(int(part))

unique_numbers = []
for num in numbers:
    # Если числа еще нет в новом списке, добавляем его
    if num not in unique_numbers:
        unique_numbers.append(num)

print(f"Без повторов: {unique_numbers}")
