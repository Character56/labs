from functools import wraps


def safe_exec(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ZeroDivisionError:
            print("Ошибка: Деление на ноль!")
            return 0

    return wrapper


@safe_exec
def divide(a, b):
    return a / b


if __name__ == "__main__":
    print(f"Результат 1: {divide(10, 2)}")
    print(f"Результат 2: {divide(5, 0)}")
