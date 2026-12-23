# 1. Функция поиска
def task_1(arr):
    for i in arr:
        if i == 100:
            return True
    return False


# O(n) в худшем случае: проверяются все n элементов.
# В лучшем случае O(1), если 100 стоит первым.


# 2. Функция доступа
def task_2(arr):
    return arr[0] + arr[-1]


# O(1): доступ к первому и последнему элементам по индексу.


# 3. Функция пар
def task_3(arr):
    count = 0
    for i in arr:
        for j in arr:
            if i == j:
                count += 1
    return count


# O(n²): два вложенных цикла по n элементов каждый.


if __name__ == "__main__":
    numbers = [1, 2, 100, 2]
    print(task_1(numbers))
    print(task_2(numbers))
    print(task_3(numbers))
