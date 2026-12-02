# variant.py — выборка чисел, кратных 5 (Вариант 14)

text = input("Введите целые числа через пробел: ")
numbers = []

for part in text.split():
    numbers.append(int(part))

# Создаем список по условию
multiples_of_5 = []
for num in numbers:
    if num % 5 == 0:
        multiples_of_5.append(num)

# Считаем показатели
count = len(multiples_of_5)
total_sum = sum(multiples_of_5)
sorted_copy = sorted(multiples_of_5)

print(f"Выборка: {multiples_of_5}")
print(f"Количество: {count}")
print(f"Сумма: {total_sum}")
print(f"Отсортированная копия: {sorted_copy}")
