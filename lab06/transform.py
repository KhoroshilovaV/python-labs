# transform.py — замена отрицательных чисел их модулями

text = input("Введите целые числа через пробел: ")

numbers = []
for part in text.split():
    numbers.append(int(part))

# Создаем НОВЫЙ список
positive_numbers = []
for num in numbers:
    if num < 0:
        positive_numbers.append(-num) # или abs(num)
    else:
        positive_numbers.append(num)

print(f"Исходный список: {numbers}")
print(f"Новый список: {positive_numbers}")
