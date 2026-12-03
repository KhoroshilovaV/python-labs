# analysis.py — функции для работы с JSON и анализа задач

def validate_todos(data):
    """Строгая проверка структуры данных согласно заданию."""
    if type(data) is not list:
        raise ValueError("Корень JSON должен быть списком")

    seen_ids = set()
    for i, record in enumerate(data):
        if type(record) is not dict:
            raise ValueError(f"Запись {i} должна быть словарем")
        
        if "id" not in record or type(record["id"]) is not int or record["id"] <= 0:
            raise ValueError(f"Запись {i}: поле 'id' должно быть положительным целым числом")
        if record["id"] in seen_ids:
            raise ValueError(f"Запись {i}: id {record['id']} повторяется")
        seen_ids.add(record["id"])

        if "userId" not in record or type(record["userId"]) is not int or record["userId"] <= 0:
            raise ValueError(f"Запись {i}: поле 'userId' должно быть положительным целым числом")

        if "title" not in record or type(record["title"]) is not str or not record["title"].strip():
            raise ValueError(f"Запись {i}: поле 'title' должно быть непустой строкой")

        if "completed" not in record or type(record["completed"]) is not bool:
            raise ValueError(f"Запись {i}: поле 'completed' должно быть логическим (True/False)")

def completion_counts(todos):
    """Возвращает словарь {userId: количество завершенных задач}."""
    counts = {}
    for record in todos:
        user = record["userId"]
        if user not in counts:
            counts[user] = 0
        if record["completed"]:
            counts[user] += 1
    return counts

def top_users(counts):
    """Возвращает отсортированный список id пользователей с максимумом завершенных."""
    if not counts:
        return []
    max_completed = max(counts.values())
    if max_completed == 0:
        return []
    return sorted([user_id for user_id, count in counts.items() if count == max_completed])

def select_tasks(todos, user_id, parameter=None):
    """
    Вариант 14: Незавершённые задачи с длиной названия не меньше порога (parameter).
    """
    result = []
    for task in todos:
        if task["userId"] == user_id:
            if not task["completed"]:
                # parameter — порог длины названия
                if parameter is None or len(task["title"]) >= parameter:
                    result.append(task["id"])
    return result
