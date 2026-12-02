#variant.py  — расчет плиток (Вариант 14)

total_volume = int(input("Общее количество плиток (>= 0): "))
capacity = int(input("Плиток в одной упаковке (> 0): "))

if total_volume < 0 or capacity <= 0:
    print("Ошибка: объем должен быть >= 0, вместимость должна быть > 0.")
else:
    # 1. Количество полностью заполненных упаковок
    full_units = total_volume // capacity
    
    # 2. Остаток плиток (которые не влезли в полные упаковки)
    remainder = total_volume % capacity
    
    # 3. Минимальное число упаковок для размещения всего объема
    total_units = (total_volume + capacity - 1) // capacity
    
    print(f"Полных упаковок: {full_units}")
    print(f"Остаток плиток: {remainder}")
    print(f"Всего упаковок нужно: {total_units}")
