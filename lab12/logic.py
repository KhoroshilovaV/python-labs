# logic.py — проверка, добавление, поиск, статус, удаление, статистика

def validate_records(records):
    """Проверяет список записей по правилам."""
    if type(records) is not list:
        raise ValueError("Корень JSON должен быть списком")
    
    seen_ids = set()
    for i, rec in enumerate(records):
        if type(rec) is not dict:
            raise ValueError(f"Запись {i}: должна быть словарем")
            
        for key in ["id", "title", "category", "amount", "completed"]:
            if key not in rec:
                raise ValueError(f"Запись {i}: отсутствует ключ '{key}'")
                
        if type(rec["id"]) is not int or rec["id"] <= 0:
            raise ValueError(f"Запись {i}: 'id' должен быть положительным целым")
        if rec["id"] in seen_ids:
            raise ValueError(f"Запись {i}: ID {rec['id']} повторяется")
        seen_ids.add(rec["id"])
        
        if type(rec["title"]) is not str or not rec["title"].strip():
            raise ValueError(f"Запись {i}: 'title' должен быть непустой строкой")
            
        if type(rec["category"]) is not str or not rec["category"].strip():
            raise ValueError(f"Запись {i}: 'category' должен быть непустой строкой")
            
        if type(rec["amount"]) is not int or rec["amount"] < 0:
            raise ValueError(f"Запись {i}: 'amount' должен быть целым >= 0")
            
        if type(rec["completed"]) is not bool:
            raise ValueError(f"Запись {i}: 'completed' должен быть строго bool")

def add_record(records, title, category, amount):
    """Добавляет новую запись. Возвращает созданную запись."""
    new_id = max([r["id"] for r in records], default=0) + 1
    new_rec = {
        "id": new_id,
        "title": title.strip(),
        "category": category.strip(),
        "amount": amount,
        "completed": False
    }
    records.append(new_rec)
    return new_rec

def find_records(records, query):
    """Ищет записи по подстроке в названии (без учета регистра)."""
    query = query.lower()
    return [r for r in records if query in r["title"].lower()]

def set_completed(records, record_id, completed):
    """Меняет статус. Возвращает True при успехе, False если ID не найден."""
    for r in records:
        if r["id"] == record_id:
            r["completed"] = completed
            return True
    return False

def delete_record(records, record_id):
    """Удаляет запись по ID. Возвращает True при успехе, False если ID не найден."""
    for i, r in enumerate(records):
        if r["id"] == record_id:
            records.pop(i)
            return True
    return False

def statistics(records):
    """Возвращает словарь со статистикой."""
    total = len(records)
    completed = sum(1 for r in records if r["completed"])
    amount_sum = sum(r["amount"] for r in records)
    
    cat_sums = {}
    for r in records:
        cat = r["category"].strip()
        cat_sums[cat] = cat_sums.get(cat, 0) + r["amount"]
        
    return {
        "total": total,
        "completed": completed,
        "not_completed": total - completed,
        "total_amount": amount_sum,
        "categories": cat_sums
    }
