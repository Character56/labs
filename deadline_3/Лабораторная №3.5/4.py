from time import perf_counter


def find_pair_slow(arr, target):
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] + arr[j] == target:
                return arr[i], arr[j]
    return None


def find_pair_fast(arr, target):
    seen = set()
    for number in arr:
        complement = target - number
        if complement in seen:
            return complement, number
        seen.add(number)
    return None


if __name__ == "__main__":
    numbers = list(range(10000))
    target = 19997  # Пара расположена в конце списка.

    start = perf_counter()
    print("Медленный поиск:", find_pair_slow(numbers, target))
    slow_time = perf_counter() - start

    start = perf_counter()
    print("Быстрый поиск:", find_pair_fast(numbers, target))
    fast_time = perf_counter() - start

    print(f"O(n²): {slow_time:.6f} сек")
    print(f"O(n):  {fast_time:.6f} сек")
    print(f"Ускорение: {slow_time / fast_time:.1f} раз")

    # Множество обеспечивает поиск дополнения в среднем за O(1).
    # Итоговая сложность O(n) в среднем, дополнительная память O(n).
