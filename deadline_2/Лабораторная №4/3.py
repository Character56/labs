tasks = []

while True:
    print("\n1 - Показать все задачи")
    print("2 - Добавить задачу")
    print("3 - Отметить задачу как выполненную")
    print("4 - Выйти")
    choice = input("Выберите действие: ")

    if choice == "1" or choice == "3":
        if not tasks:
            print("Список задач пуст.")
            continue

        print("Ваши задачи:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

        if choice == "3":
            number = input("Какую задачу выполнили? ")
            if number.isdecimal() and 1 <= int(number) <= len(tasks):
                removed = tasks.pop(int(number) - 1)
                print(f'Задача "{removed}" удалена!')
            else:
                print("Неверный номер задачи.")

    elif choice == "2":
        task = input("Введите описание задачи: ").strip()
        if task:
            tasks.append(task)
            print("Задача добавлена!")
        else:
            print("Описание не должно быть пустым.")
    elif choice == "4":
        break
    else:
        print("Неверный пункт меню.")
