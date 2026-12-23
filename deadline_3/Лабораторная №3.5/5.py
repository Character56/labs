import sys


def create_list(n):
    return [x ** 2 for x in range(n + 1)]


def create_gen(n):
    return (x ** 2 for x in range(n + 1))


if __name__ == "__main__":
    n = 1_000_000
    lst = create_list(n)
    gen = create_gen(n)

    print(f"Размер списка: {sys.getsizeof(lst)} байт")
    print(f"Размер генератора: {sys.getsizeof(gen)} байт")

    # Список хранит все значения: O(n) по памяти.
    # Генератор вычисляет значения по одному: O(1) по памяти.
    # getsizeof измеряет только сам объект, не все вложенные числа.
