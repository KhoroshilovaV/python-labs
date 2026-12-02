# palindrome.py — проверка текста на палиндром

text = input("Введите текст: ")

# Игнорируем регистр и обычные пробелы
# .lower() делает все буквы строчными, .replace(" ", "") удаляет обычные пробелы
cleaned = text.lower().replace(" ", "")

if len(cleaned) == 0:
    print("Нет текста")
elif cleaned == cleaned[::-1]:
    print("Палиндром")
else:
    print("Не палиндром")
