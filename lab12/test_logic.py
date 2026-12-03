# test_logic.py
from logic import add_record, find_records, set_completed, delete_record, statistics

def test_logic():
    # 1. Добавление и ID
    records = []
    r1 = add_record(records, " Конференция ", " образование ", 100)
    assert r1["id"] == 1
    assert r1["title"] == "Конференция"
    assert r1["completed"] == False
    
    r2 = add_record(records, "Субботник", "экология", 50)
    assert r2["id"] == 2
    
    # 2. Поиск
    assert len(find_records(records, "КОНФЕРЕНЦИЯ")) == 1
    assert len(find_records(records, "нет такого")) == 0
    
    # 3. Статус
    assert set_completed(records, 1, True) == True
    assert set_completed(records, 99, True) == False
    assert records[0]["completed"] == True
    
    # 4. Статистика
    stats = statistics(records)
    assert stats["total"] == 2
    assert stats["completed"] == 1
    assert stats["not_completed"] == 1
    assert stats["total_amount"] == 150
    assert stats["categories"]["образование"] == 100
    
    # 5. Удаление
    assert delete_record(records, 1) == True
    assert len(records) == 1
    assert records[0]["id"] == 2 # ID не сместился
    
    # 6. Новый ID после удаления
    r3 = add_record(records, "Новое", "спорт", 10)
    assert r3["id"] == 3
    
    print("Тесты логики пройдены!")

if __name__ == "__main__":
    test_logic()
