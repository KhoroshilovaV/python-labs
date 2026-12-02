# statistics.py — сумма, количество положительных и максимум

n = int(input("Введите количество чисел (n >= 1): "))

if n < 1:
    print("Ошибка: n должно быть >= 1")
else:
    total_sum = 0
    positive_count = 0
    
    # Запрашиваем первое число отдельно, чтобы сразу взять его за максимум
    first_num = int(input(f"Число 1: "))
    maximum = first_num
    total_sum += first_num
    if first_num > 0:
        positive_count += 1
        
    # Запрашиваем остальные числа
    for i in range(2, n + 1):
        num = int(input(f"Число {i}: "))
        total_sum += num
        if num > 0:
            positive_count += 1
        if num > maximum:
            maximum = num
            
    print(f"Сумма: {total_sum}")
    print(f"Положительных: {positive_count}")
    print(f"Максимум: {maximum}")
