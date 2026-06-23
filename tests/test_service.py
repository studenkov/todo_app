import pytest
from src.service import TaskManager

def test_add_task_success(temp_db):
    manager = TaskManager(temp_db)
    task = manager.add_task("Купить молоко", "Зайти в магазин", "Низкий", "2026-12-31")
    assert task["id"] == 1
    assert task["status"] == "Новая"
    assert len(manager.get_all_tasks()) == 1

def test_add_task_empty_title(temp_db):
    manager = TaskManager(temp_db)
    with pytest.raises(ValueError, match="Название задачи не может быть пустым."):
        manager.add_task("   ", "Описание", "Низкий", "2026-12-31")

def test_add_task_invalid_priority(temp_db):
    manager = TaskManager(temp_db)
    with pytest.raises(ValueError, match="Недопустимый приоритет"):
        manager.add_task("Тест", "Описание", "Критический", "2026-12-31")

def test_add_task_invalid_deadline(temp_db):
    manager = TaskManager(temp_db)
    with pytest.raises(ValueError, match="Неверный формат даты дедлайна"):
        manager.add_task("Тест", "Описание", "Низкий", "31-12-2026")

def test_get_task_by_id_success(temp_db):
    manager = TaskManager(temp_db)
    created = manager.add_task("Задача 1", "", "Низкий", "2026-12-31")
    fetched = manager.get_task_by_id(created["id"])
    assert fetched == created

def test_get_task_by_id_not_found(temp_db):
    manager = TaskManager(temp_db)
    with pytest.raises(KeyError):
        manager.get_task_by_id(999)

def test_update_task_status_success(temp_db):
    manager = TaskManager(temp_db)
    task = manager.add_task("Задача", "", "Средний", "2026-12-31")
    updated = manager.update_task_status(task["id"], "В процессе")
    assert updated["status"] == "В процессе"

def test_update_task_status_invalid(temp_db):
    manager = TaskManager(temp_db)
    task = manager.add_task("Задача", "", "Средний", "2026-12-31")
    with pytest.raises(ValueError):
        manager.update_task_status(task["id"], "Архив")

def test_update_task_status_not_found(temp_db):
    manager = TaskManager(temp_db)
    with pytest.raises(KeyError):
        manager.update_task_status(999, "Выполнена")

def test_delete_task_success(temp_db):
    manager = TaskManager(temp_db)
    task = manager.add_task("Удалить меня", "", "Высокий", "2026-12-31")
    assert manager.delete_task(task["id"]) is True
    assert len(manager.get_all_tasks()) == 0

def test_delete_task_not_found(temp_db):
    manager = TaskManager(temp_db)
    with pytest.raises(KeyError):
        manager.delete_task(999)

def test_filter_tasks(temp_db):
    manager = TaskManager(temp_db)
    manager.add_task("Т1", "", "Высокий", "2026-12-31")
    t2 = manager.add_task("Т2", "", "Низкий", "2026-12-31")
    manager.update_task_status(t2["id"], "В процессе")
    
    high_priority = manager.filter_tasks(priority="Высокий")
    assert len(high_priority) == 1
    assert high_priority[0]["title"] == "Т1"
    
    in_progress = manager.filter_tasks(status="В процессе")
    assert len(in_progress) == 1
    assert in_progress[0]["title"] == "Т2"
