from functools import wraps


def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Вызов функции {func.__name__} с аргументами: {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"Результат: {result}")
        return result

    return wrapper


@logger
def add(a, b):
    return a + b


if __name__ == "__main__":
    add(5, 10)
