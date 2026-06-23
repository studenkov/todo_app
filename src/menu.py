import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.service import TaskManager

def main():
    db_path = os.path.join("data", "tasks.json")
    manager = TaskManager(db_path)

    while True:
        print("\n--- МЕНЕДЖЕР ЗАДАЧ ---")
        print("1. Показать все задачи")
        print("2. Добавить задачу")
        print("3. Изменить статус задачи")
        print("4. Удалить задачу")
        print("5. Фильтровать задачи")
        print("6. Выход")
        
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            tasks = manager.get_all_tasks()
            if not tasks:
                print("Список задач пуст.")
            for t in tasks:
                print(f"[{t['id']}] {t['title']} | Приоритет: {t['priority']} | Дедлайн: {t['deadline']} | Статус: {t['status']}")
        
        elif choice == "2":
            title = input("Название: ")
            desc = input("Описание: ")
            priority = input("Приоритет (Низкий, Средний, Высокий): ")
            deadline = input("Дедлайн (ГГГГ-ММ-ДД): ")
            try:
                manager.add_task(title, desc, priority, deadline)
                print("Задача успешно добавлена.")
            except ValueError as e:
                print(f"Ошибка: {e}")
        
        elif choice == "3":
            try:
                task_id = int(input("Введите ID задачи: "))
                status = input("Новый статус (Новая, В процессе, Выполнена): ")
                manager.update_task_status(task_id, status)
                print("Статус обновлен.")
            except (ValueError, KeyError) as e:
                print(f"Ошибка: {e}")
        
        elif choice == "4":
            try:
                task_id = int(input("Введите ID задачи для удаления: "))
                manager.delete_task(task_id)
                print("Задача удалена.")
            except (ValueError, KeyError) as e:
                print(f"Ошибка: {e}")
                
        elif choice == "5":
            priority = input("Фильтр по приоритету (оставьте пустым для пропуска): ").strip() or None
            status = input("Фильтр по статусу (оставьте пустым для пропуска): ").strip() or None
            tasks = manager.filter_tasks(priority=priority, status=status)
            for t in tasks:
                print(f"[{t['id']}] {t['title']} | Приоритет: {t['priority']} | Статус: {t['status']}")
        
        elif choice == "6":
            break
        else:
            print("Некорректный ввод.")

if __name__ == "__main__":
    main()
