# variant.py — поиск слов с четной длиной (Вариант 14)

text = input("Введите строку: ")

# Разбиваем строку по пробельным символам
words = text.split()
count = 0

for word in words:
    # Удаляем знаки препинания с краев и переводим в нижний регистр
    clean_word = word.strip(".,!?;:").lower()
    
    # Пропускаем пустые результаты
    if len(clean_word) == 0:
        continue
    
    # Проверяем условие: длина четная (остаток от деления на 2 равен 0)
    if len(clean_word) % 2 == 0:
        print(clean_word)
        count += 1

if count == 0:
    print("Нет совпадений")

print(f"Общее количество: {count}")
