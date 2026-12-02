# collections_lab.py — функции для работы со словарями, множествами и кортежами

# --- Задание 1. Частоты слов ---
def word_counts(text):
    """
    Возвращает словарь {слово: количество}.
    Нижний регистр, разбиение по пробелам, удаление пунктуации с краев.
    """
    counts = {}
    words = text.lower().split()
    for word in words:
        clean_word = word.strip(".,!?;:")
        if clean_word:  # Пропускаем пустые результаты
            counts[clean_word] = counts.get(clean_word, 0) + 1
    return counts

def print_word_counts(counts):
    """Выводит пары слово-количество по алфавиту."""
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")

# --- Задание 2. Учебные интересы ---
def common_topics(first, second):
    """Возвращает отсортированный список общих тем (пересечение)."""
    return sorted(list(set(first) & set(second)))

def all_topics(first, second):
    """Возвращает отсортированный список всех уникальных тем (объединение)."""
    return sorted(list(set(first) | set(second)))

# --- Задание 4. Индивидуальный вариант (14: План мероприятий) ---
def totals_by_category(records):
    """Возвращает словарь {категория: сумма amount}."""
    totals = {}
    for record in records:
        category = record["category"]
        amount = record["amount"]
        # Используем .get() для безопасного суммирования
        totals[category] = totals.get(category, 0) + amount
    return totals

def titles_in_category(records, category):
    """Возвращает список названий в исходном порядке для заданной категории."""
    titles = []
    for record in records:
        if record["category"] == category:
            titles.append(record["title"])
    return titles


# --- Дополнительно. Сортировка пар ---
def sorted_category_totals(records):
    """Возвращает список пар (category, total), отсортированных по убыванию суммы, затем по имени."""
    totals = totals_by_category(records)
    # Преобразуем в список пар и сортируем
    pairs = list(totals.items())
    # Сначала по убыванию суммы (x[1]), затем по возрастанию названия (x[0])
    return sorted(pairs, key=lambda x: (-x[1], x[0]))


# --- Блок для интерактивного запуска ---
if __name__ == "__main__":
    print("--- Задание 3: Запись и пара ---")
    record = {"title": "Python", "hours": 4}
    record["hours"] = 6
    record["completed"] = False
    print(f"Словарь: {record}")

    pair = (record["title"], record["hours"])
    title, hours = pair
    print(f"Кортеж: {pair}")
    print(f"Распаковка: Title = {title}, Hours = {hours}")

    print("\n--- Вариант 14: План мероприятий ---")
    # Пример с 5 записями, как требует задание (3 категории, одна повторяется)
    my_records = [
        {"title": "Конференция по IT", "category": "образование", "amount": 120},
        {"title": "Весенний субботник", "category": "экология", "amount": 45},
        {"title": "Хакатон", "category": "образование", "amount": 80},
        {"title": "Сбор макулатуры", "category": "экология", "amount": 30},
        {"title": "Концерт ко Дню города", "category": "культура", "amount": 500},
    ]
    
    summary = totals_by_category(my_records)
    print(f"Сводка по категориям: {summary}")
    
    search_cat = input("Введите категорию для поиска (например, образование): ")
    found_titles = titles_in_category(my_records, search_cat)
    print(f"Названия в категории '{search_cat}': {found_titles}")

    print("\n--- Дополнительно: сортировка по сумме ---")
    print(sorted_category_totals(my_records))
