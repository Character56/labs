from time import perf_counter


if __name__ == "__main__":
    numbers = list(range(100_000))
    start = perf_counter()
    for _ in range(1000):
        numbers.pop(0)
    front_time = perf_counter() - start

    numbers = list(range(100_000))
    start = perf_counter()
    for _ in range(1000):
        numbers.pop()
    end_time = perf_counter() - start

    print(f"pop(0): {front_time:.6f} сек")
    print(f"pop():  {end_time:.6f} сек")
    print(f"Разница: {front_time / end_time:.1f} раз")

    # pop(0) — O(n), поскольку сдвигаются оставшиеся элементы.
    # pop() — O(1) амортизированно: сдвиг не нужен.
    # Поэтому удаление с конца обычно значительно быстрее.
