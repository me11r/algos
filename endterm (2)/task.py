"""
ОБЪЕКТ ЗАДАЧИ (Task)
Представляет одну задачу в системе со всеми её атрибутами.
"""

from datetime import datetime


class Task:
    """
    Класс, который описывает ОДНУ задачу.
    """
    
    def __init__(self, task_id, description, components=None, priority=0, timestamp=None):
        """
        Создаем новую задачу.
        
        Args:
            task_id: Уникальный номер задачи (например, 101)
            description: Описание - что делать (например, "Соедини A с B")
            components: Список компонентов, которые нужно соединить
            priority: Приоритет (0 = нормальный, выше = важнее)
            timestamp: Когда создана задача
        """
        self.task_id = task_id                           # ID задачи
        self.description = description                  # Описание задачи
        self.components = components if components else []  # Какие компоненты затрагивает
        self.priority = priority                        # Приоритет
        self.timestamp = timestamp if timestamp else datetime.now()  # Когда создана
        self.status = "pending"  # Статус: ожидание, обработка, выполнено, отменено
    
    def mark_processed(self):
        """Отметить что задача выполнена."""
        self.status = "processed"
    
    def mark_undone(self):
        """Отметить что задача отменена."""
        self.status = "undone"
    
    def __str__(self):
        """Красиво выводим информацию о задаче."""
        components_str = f", Компоненты: {self.components}" if self.components else ""
        return f"Задача {self.task_id}: {self.description}{components_str} (Приоритет: {self.priority})"
    
    def __repr__(self):
        """Подробный вывод задачи для отладки."""
        return (f"Task(id={self.task_id}, desc='{self.description}', "
                f"components={self.components}, priority={self.priority}, "
                f"timestamp={self.timestamp}, status={self.status})")
