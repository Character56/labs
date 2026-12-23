from time import perf_counter


def binary_search(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:
        middle = (left + right) // 2
        if arr[middle] == target:
            return middle
        if target < arr[middle]:
            right = middle - 1
        else:
            left = middle + 1

    return -1


if __name__ == "__main__":
    numbers = list(range(10_000_001))
    target = -1

    start = perf_counter()
    found_linear = target in numbers
    linear_time = perf_counter() - start

    start = perf_counter()
    index = binary_search(numbers, target)
    binary_time = perf_counter() - start

    print(f"Линейный поиск O(n): {found_linear}, {linear_time:.8f} сек")
    print(f"Бинарный поиск O(log n): {index}, {binary_time:.8f} сек")
    print(f"Ускорение: {linear_time / binary_time:.1f} раз")

    # Бинарный поиск делит диапазон пополам на каждом шаге.
