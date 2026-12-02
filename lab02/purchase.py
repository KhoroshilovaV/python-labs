# purchase.py — расчет стоимости покупки и сдачи

price = int(input("Цена одной тетради (целые рубли): "))
count = int(input("Количество тетрадей: "))
paid = int(input("Переданная сумма (руб.): "))

if price < 0 or count < 0 or paid < 0:
    print("Ошибка: отрицательные значения не допускаются.")
elif paid < price * count:
    print("Ошибка: переданной суммы недостаточно.")
else:
    total_cost = price * count
    change = paid - total_cost
    
    print(f"Стоимость покупки: {total_cost} руб.")
    print(f"Сдача: {change} руб.")
