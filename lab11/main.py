# main.py — чтение, анализ и сохранение данных
import json
from pathlib import Path
from analysis import validate_todos, completion_counts, top_users, select_tasks

def read_positive_integer(prompt):
    while True:
        text = input(prompt)
        try:
            number = int(text)
            if number <= 0:
                print("Ошибка: число должно быть больше нуля.")
            else:
                return number
        except ValueError:
            print("Ошибка: нужно ввести целое число.")

def main():
    folder = Path(__file__).resolve().parent
    input_path = folder / "todos.json"
    leaders_path = folder / "leaders.json"
    selected_path = folder / "selected.json"

    # 1. Чтение и проверка
    try:
        with open(input_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        validate_todos(data)
    except FileNotFoundError:
        print("Ошибка: файл todos.json не найден.")
        return
    except json.JSONDecodeError as e:
        print(f"Ошибка синтаксиса JSON: {e}")
        return
    except ValueError as e:
        print(f"Ошибка структуры данных: {e}")
        return
    except OSError as e:
        print(f"Ошибка доступа к файлу: {e}")
        return

    # 2. Анализ
    counts = completion_counts(data)
    leaders = top_users(counts)
    print(f"Счетчики завершенных задач: {counts}")
    print(f"Лидеры: {leaders}")

    # Сохраняем завершенные задачи лидеров (сохраняя исходный порядок)
    leader_tasks = [task["id"] for task in data if task["userId"] in leaders and task["completed"]]
    with open(leaders_path, "w", encoding="utf-8") as file:
        json.dump(leader_tasks, file, ensure_ascii=False, indent=2)

    # 3. Вариант 14
    print("\n--- Вариант 14: Незавершённые задачи с длиной названия >= порога ---")
    user_id = read_positive_integer("Введите user_id: ")
    threshold = read_positive_integer("Введите минимальную длину названия (порог): ")

    selected_ids = select_tasks(data, user_id, threshold)
    print(f"Результат выборки: {selected_ids}")

    # Сохраняем выборку
    with open(selected_path, "w", encoding="utf-8") as file:
        json.dump(selected_ids, file, ensure_ascii=False, indent=2)
    print("Выборка сохранена в selected.json")

if __name__ == "__main__":
    main()
