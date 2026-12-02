# time_parts.py — перевод секунд в часы, минуты и секунды

total_seconds = int(input("Введите общее количество секунд (>= 0): "))

if total_seconds < 0:
    print("Ошибка: количество секунд не может быть отрицательным.")
else:
    hours = total_seconds // 3600
    remaining_seconds = total_seconds % 3600
    minutes = remaining_seconds // 60
    seconds = remaining_seconds % 60
    
    print(f"{total_seconds} секунд = {hours} ч {minutes} мин {seconds} с")
