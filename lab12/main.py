# main.py — интерфейс программы
from pathlib import Path
from storage import load_records, save_records
from logic import add_record, find_records, set_completed, delete_record, statistics

DATA_FILE = Path(__file__).resolve().parent / "data.json"

def input_positive_int(prompt):
    while True:
        val = input(prompt).strip()
        try:
            num = int(val)
            if num < 0:
                print("Ошибка: число не может быть отрицательным.")
            else:
                return num
        except ValueError:
            print("Ошибка: нужно ввести целое число.")

def input_non_empty_string(prompt):
    while True:
        val = input(prompt).strip()
        if not val:
            print("Ошибка: строка не может быть пустой.")
        else:
            return val

def show_records(records):
    if not records:
        print("\nНет записей.")
        return
    print("\n--- Список мероприятий ---")
    # Сортируем по ID
    sorted_recs = sorted(records, key=lambda x: x["id"])
    for r in sorted_recs:
        status = "Проведено" if r["completed"] else "Не проведено"
        print(f"[{r['id']}] {r['title']} | Категория: {r['category']} | Участников: {r['amount']} | {status}")

def show_statistics(records):
    stats = statistics(records)
    print("\n--- Статистика ---")
    print(f"Всего мероприятий: {stats['total']}")
    print(f"Проведено: {stats['completed']}")
    print(f"Не проведено: {stats['not_completed']}")
    print(f"Общее количество участников: {stats['total_amount']}")
    print("Участники по категориям:")
    for cat in sorted(stats["categories"].keys()):
        print(f"  {cat}: {stats['categories'][cat]}")

def main():
    try:
        records = load_records(DATA_FILE)
        print(f"Загружено записей: {len(records)}")
    except FileNotFoundError:
        print("Файл data.json не найден. Начинаем с пустого списка.")
        records = []
    except Exception as e:
        print(f"Ошибка загрузки данных: {e}")
        return

    while True:
        print("\n=== МЕНЮ ===")
        print("1. Показать записи")
        print("2. Добавить запись")
        print("3. Найти записи")
        print("4. Изменить статус")
        print("5. Удалить запись")
        print("6. Показать статистику")
        print("7. Сохранить данные")
        print("0. Выйти")
        
        choice = input("Выберите действие: ").strip()
        
        if choice == "1":
            show_records(records)
        elif choice == "2":
            title = input_non_empty_string("Название мероприятия: ")
            category = input_non_empty_string("Категория: ")
            amount = input_positive_int("Количество участников: ")
            rec = add_record(records, title, category, amount)
            print(f"Добавлено мероприятие с ID {rec['id']}.")
        elif choice == "3":
            query = input_non_empty_string("Введите подстроку для поиска: ")
            found = find_records(records, query)
            if not found:
                print("Ничего не найдено.")
            else:
                for r in found:
                    status = "Проведено" if r["completed"] else "Не проведено"
                    print(f"[{r['id']}] {r['title']} | Участников: {r['amount']} | {status}")
        elif choice == "4":
            show_records(records)
            rec_id = input_positive_int("Введите ID для изменения статуса: ")
            ans = input("Проведено? (да/нет): ").strip().lower()
            if ans in ["да", "yes", "1"]:
                new_status = True
            elif ans in ["нет", "no", "0"]:
                new_status = False
            else:
                print("Неверный ответ. Статус не изменен.")
                continue
            if set_completed(records, rec_id, new_status):
                print("Статус обновлен.")
            else:
                print("Мероприятие с таким ID не найдено.")
        elif choice == "5":
            show_records(records)
            rec_id = input_positive_int("Введите ID для удаления: ")
            confirm = input(f"Вы уверены, что хотите удалить мероприятие {rec_id}? (да/нет): ").strip().lower()
            if confirm == "да":
                if delete_record(records, rec_id):
                    print("Запись удалена.")
                else:
                    print("Запись с таким ID не найдена.")
            else:
                print("Удаление отменено.")
        elif choice == "6":
            show_statistics(records)
        elif choice == "7":
            try:
                save_records(DATA_FILE, records)
                print("Данные успешно сохранены.")
            except Exception as e:
                print(f"Ошибка сохранения: {e}")
        elif choice == "0":
            ans = input("Сохранить данные перед выходом? (да/нет): ").strip().lower()
            if ans == "да":
                try:
                    save_records(DATA_FILE, records)
                    print("Данные сохранены. Выход.")
                    break
                except Exception as e:
                    print(f"Ошибка сохранения: {e}. Вы остаетесь в меню.")
            elif ans == "нет":
                print("Выход без сохранения.")
                break
            else:
                print("Неверный ответ. Повторите.")
        else:
            print("Неизвестная команда. Попробуйте снова.")

if __name__ == "__main__":
    main()
