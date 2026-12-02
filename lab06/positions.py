# positions.py — поиск всех индексов максимального элемента

text = input("Введите целые числа через пробел: ")

if text.strip() == "":
    print("Нет данных")
else:
    numbers = []
    for part in text.split():
        numbers.append(int(part))

    max_val = max(numbers)
    max_positions = []
    
    # Используем enumerate для получения индекса и значения
    for index, value in enumerate(numbers):
        if value == max_val:
            max_positions.append(index)
            
    print(max_positions)
