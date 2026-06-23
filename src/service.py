from datetime import datetime
from src.storage import load_data, save_data

VALID_PRIORITIES = {"Низкий", "Средний", "Высокий"}
VALID_STATUSES = {"Новая", "В процессе", "Выполнена"}

class TaskManager:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def _validate_task_data(self, title: str, priority: str, deadline: str):
        if not title or not title.strip():
            raise ValueError("Название задачи не может быть пустым.")
        if priority not in VALID_PRIORITIES:
            raise ValueError(f"Недопустимый приоритет. Допустимые: {', '.join(VALID_PRIORITIES)}")
        try:
            datetime.strptime(deadline, "%Y-%m-%d")
        except ValueError:
            raise ValueError("Неверный формат даты дедлайна. Используйте ГГГГ-ММ-ДД.")

    def add_task(self, title: str, description: str, priority: str, deadline: str) -> dict:
        self._validate_task_data(title, priority, deadline)
        tasks = load_data(self.file_path)
        
        next_id = max([task["id"] for task in tasks], default=0) + 1
        
        new_task = {
            "id": next_id,
            "title": title.strip(),
            "description": description.strip(),
            "priority": priority,
            "deadline": deadline,
            "status": "Новая"
        }
        tasks.append(new_task)
        save_data(self.file_path, tasks)
        return new_task

    def get_all_tasks(self) -> list:
        return load_data(self.file_path)

    def get_task_by_id(self, task_id: int) -> dict:
        tasks = load_data(self.file_path)
        for task in tasks:
            if task["id"] == task_id:
                return task
        raise KeyError(f"Задача с ID {task_id} not found.")

    def update_task_status(self, task_id: int, new_status: str) -> dict:
        if new_status not in VALID_STATUSES:
            raise ValueError(f"Недопустимый статус. Допустимые: {', '.join(VALID_STATUSES)}")
        
        tasks = load_data(self.file_path)
        for task in tasks:
            if task["id"] == task_id:
                task["status"] = new_status
                save_data(self.file_path, tasks)
                return task
        raise KeyError(f"Задача с ID {task_id} не найдена.")

    def delete_task(self, task_id: int) -> bool:
        tasks = load_data(self.file_path)
        initial_count = len(tasks)
        tasks = [task for task in tasks if task["id"] != task_id]
        
        if len(tasks) == initial_count:
            raise KeyError(f"Задача с ID {task_id} не найдена.")
        
        save_data(self.file_path, tasks)
        return True

    def filter_tasks(self, priority: str = None, status: str = None) -> list:
        tasks = load_data(self.file_path)
        if priority:
            tasks = [t for t in tasks if t["priority"] == priority]
        if status:
            tasks = [t for t in tasks if t["status"] == status]
        return tasks
