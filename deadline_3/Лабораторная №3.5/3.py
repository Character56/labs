import random
from time import perf_counter


def find_duplicates(arr):
    duplicates = set()
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] == arr[j]:
                duplicates.add(arr[i])
    return duplicates


def measure(numbers):
    start = perf_counter()
    duplicates = find_duplicates(numbers)
    elapsed = perf_counter() - start
    print(f"{len(numbers)} элементов: {elapsed:.6f} сек")
    print(f"Найдено разных дубликатов: {len(duplicates)}")
    return elapsed


if __name__ == "__main__":
    random.seed(42)
    numbers = [random.randint(0, 10000) for _ in range(10000)]
    small_time = measure(numbers[:5000])
    large_time = measure(numbers)
    print(f"Время выросло в {large_time / small_time:.2f} раза.")
    print("Теоретически ожидается рост примерно в 4 раза: O(n²).")
