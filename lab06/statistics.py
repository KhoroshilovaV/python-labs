# statistics.py — статистика введенных чисел

text = input("Введите целые числа через пробел: ")

if text.strip() == "":
    print("Нет данных")
else:
    numbers = []
    for part in text.split():
        numbers.append(int(part))
        
    count = len(numbers)
    total_sum = sum(numbers)
    minimum = min(numbers)
    maximum = max(numbers)
    average = total_sum / count
    
    print(f"Количество: {count}")
    print(f"Сумма: {total_sum}")
    print(f"Минимум: {minimum}")
    print(f"Максимум: {maximum}")
    print(f"Среднее: {average:.2f}")
