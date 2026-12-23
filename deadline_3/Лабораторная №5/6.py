class Task:
    def __init__(self, description, priority):
        self.description = description
        self.priority = priority


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, description, priority):
        self.tasks.append(Task(description, priority))

    def show_tasks(self):
        for task in self.tasks:
            print(f"{task.description} - {task.priority}")

    def get_high_priority_tasks(self, min_priority):
        return [task for task in self.tasks if task.priority >= min_priority]

    # В условии и примере указаны разные имена метода.
    def get_high_prior_tasks(self, min_priority):
        return self.get_high_priority_tasks(min_priority)


if __name__ == "__main__":
    manager = TaskManager()
    manager.add_task("Купить хлеб", 1)
    manager.add_task("Сделать домашку", 10)
    manager.add_task("Подготовиться к экзамену", 5)

    important = manager.get_high_priority_tasks(5)
    for task in important:
        print(task.description)
