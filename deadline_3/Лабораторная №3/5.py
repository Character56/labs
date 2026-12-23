import time


def fibonacci(n):
    if n < 0:
        raise ValueError("n должно быть неотрицательным.")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def tail_fibonacci(n, accumulator=1):
    if n < 0:
        raise ValueError("n должно быть неотрицательным.")

    def calculate(remaining, current, next_value):
        if remaining == 0:
            return current
        return calculate(remaining - 1, next_value, current + next_value)

    return calculate(n, 0, accumulator)


if __name__ == "__main__":
    n = 35

    start_time = time.perf_counter()
    print(f"Fibonacci({n}) = {fibonacci(n)}")
    naive_time = time.perf_counter() - start_time
    print(f"Time taken (Naive): {naive_time:.6f} seconds")

    start_time = time.perf_counter()
    print(f"Tail Fibonacci({n}) = {tail_fibonacci(n)}")
    tail_time = time.perf_counter() - start_time
    print(f"Time taken (Tail): {tail_time:.6f} seconds")

    # Хвостовая версия делает O(n) вызовов вместо экспоненциального
    # количества. Python не устраняет хвостовые вызовы из стека.
