"""
СИМУЛЯТОР СИСТЕМЫ (Simulator)
Объединяет Queue, Stack и Union-Find в одну систему.
Это ГЛАВНЫЙ класс, который координирует всё!
"""

from queue import Queue
from stack import Stack
from union_find import UnionFind
from task import Task


class SystemSimulator:
    """
    Главный класс! Здесь работают вместе Queue, Stack и Union-Find.
    """
    
    def __init__(self, num_components):
        """
        Инициализируем систему.
        
        Args:
            num_components: Количество компонентов для отслеживания
        """
        self.task_queue = Queue()        # Очередь входящих задач
        self.undo_stack = Stack()        # Стек для отката последних операций
        self.connectivity = UnionFind(num_components)  # Система для отслеживания связей
        self.num_components = num_components
        self.processed_count = 0
        
        # Маппинг букв (A, B, C...) в числа (0, 1, 2...)
        self.component_map = {}
        for i, char in enumerate(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']):
            self.component_map[char] = i
    
    def submit_task(self, task_id, description, components=None, priority=0):
        """
        Отправить новую задачу в систему.
        Она пойдет в очередь и будет обработана позже.
        
        Args:
            task_id: Номер задачи
            description: Что делать
            components: Какие компоненты затрагивает ['A', 'B']
            priority: Приоритет
        """
        # Переводим буквы в числа (A→0, B→1...)
        component_ids = []
        if components:
            for comp in components:
                if comp in self.component_map:
                    component_ids.append(self.component_map[comp])
        
        # Создаем новую задачу и кладем в очередь
        task = Task(task_id, description, component_ids, priority)
        self.task_queue.enqueue(task)
        print(f"✓ Задача отправлена: {task}")
    
    def process_next_task(self):
        """
        Взять следующую задачу из очереди и выполнить её.
        ПОТОК:
        1. Берем из Queue
        2. Выполняем (делаем union в Union-Find)
        3. Кладем в Stack (для отката)
        
        Returns:
            Выполненная задача или None если очередь пустая
        """
        if self.task_queue.is_empty():
            print("✗ Нечего обрабатывать. Очередь пустая.")
            return None
        
        # ШАГ 1: Берем из очереди
        task = self.task_queue.dequeue()
        task.mark_processed()
        
        # ШАГ 2: Выполняем - соединяем компоненты
        if len(task.components) >= 2:
            for i in range(len(task.components) - 1):
                comp_a = task.components[i]
                comp_b = task.components[i + 1]
                self.connectivity.union(comp_a, comp_b)  # Соединяем A с B
        
        # ШАГ 3: Кладем в стек для возможности отката
        self.undo_stack.push(task)
        self.processed_count += 1
        
        print(f"✓ Задача выполнена: {task}")
        return task
    
    def undo_last_task(self):
        """
        Отменить последнюю выполненную задачу.
        Берем из Stack и отмечаем как отменена.
        
        Returns:
            Отменённая задача или None если стек пустой
        """
        if self.undo_stack.is_empty():
            print("✗ Нечего отменять. Стек истории пустой.")
            return None
        
        task = self.undo_stack.pop()
        task.mark_undone()
        
        print(f"✓ Задача отменена: {task}")
        print("  Примечание: Union-Find не поддерживает откат. Соединения остаются.")
        
        return task
    
    def check_connectivity(self, comp_a, comp_b):
        """
        ЗАПРОС: Соединены ли два компонента?
        Спрашиваем Union-Find: connected(A, B)?
        
        Args:
            comp_a: Буква компонента (например, 'A')
            comp_b: Буква компонента (например, 'B')
            
        Returns:
            True если соединены, False иначе
        """
        if comp_a not in self.component_map or comp_b not in self.component_map:
            print(f"✗ Неверный компонент. Доступные: {list(self.component_map.keys())}")
            return False
        
        id_a = self.component_map[comp_a]
        id_b = self.component_map[comp_b]
        
        # Спрашиваем Union-Find
        connected = self.connectivity.connected(id_a, id_b)
        status = "СОЕДИНЕНЫ" if connected else "НЕ СОЕДИНЕНЫ"
        print(f"✓ Компоненты {comp_a} и {comp_b}: {status}")
        
        return connected
    
    def get_system_status(self):
        """
        Вывести текущий статус всей системы.
        Сколько задач в очереди, в стеке, сколько компонентов и т.д.
        """
        print("\n" + "="*60)
        print("СТАТУС СИСТЕМЫ")
        print("="*60)
        print(f"Задач в очереди: {self.task_queue.size()}")
        print(f"Выполненных задач (в истории): {self.undo_stack.size()}")
        print(f"Всего выполнено задач: {self.processed_count}")
        print(f"Отдельных групп компонентов: {self.connectivity.get_num_components()}")
        print("="*60 + "\n")
    
    def get_connectivity_info(self):
        """
        Вывести информацию о связанности каждого компонента.
        Какие компоненты в одной группе, размер группы и т.д.
        """
        print("\n" + "="*60)
        print("ИНФОРМАЦИЯ О СВЯЗАННОСТИ")
        print("="*60)
        
        for comp_char in sorted(self.component_map.keys()):
            comp_id = self.component_map[comp_char]
            if comp_id >= self.num_components:
                continue
            
            # Находим корень группы этого компонента
            root = self.connectivity.find(comp_id)
            size = self.connectivity.get_component_size(comp_id)
            
            # Переводим номер корня обратно в букву
            root_char = None
            for char, id_val in self.component_map.items():
                if id_val == root:
                    root_char = char
                    break
            
            print(f"Компонент {comp_char}: Корень={root_char}, Размер группы={size}")
        
        print("="*60 + "\n")


def run_demo():
    """
    Запустить демонстрацию всей системы.
    Показывает, как всё работает вместе.
    """
    print("\n" + "="*60)
    print("ДЕМОНСТРАЦИЯ СИМУЛЯТОРА СИСТЕМЫ")
    print("="*60 + "\n")
    
    # Создаем систему с 5 компонентами (A, B, C, D, E)
    system = SystemSimulator(5)
    
    # Отправляем задачи
    print("--- Отправляем задачи ---")
    system.submit_task(101, "Соедини компонент A с B", components=['A', 'B'])
    system.submit_task(102, "Соедини компонент B с C", components=['B', 'C'])
    system.submit_task(103, "Соедини компонент D с E", components=['D', 'E'])
    system.submit_task(104, "Соедини компонент C с D", components=['C', 'D'])
    
    # Обрабатываем задачи
    print("\n--- Обрабатываем задачи ---")
    system.process_next_task()
    system.process_next_task()
    system.process_next_task()
    system.process_next_task()
    
    # Проверяем связанность
    print("\n--- Проверяем связанность ---")
    system.check_connectivity('A', 'B')
    system.check_connectivity('A', 'C')
    system.check_connectivity('A', 'E')
    system.check_connectivity('A', 'D')
    
    # Выводим статусы
    system.get_system_status()
    system.get_connectivity_info()
    
    # Откатываем операции
    print("--- Отмена операций ---")
    system.undo_last_task()
    system.undo_last_task()
    
    # Финальный статус
    system.get_system_status()


if __name__ == "__main__":
    run_demo()
