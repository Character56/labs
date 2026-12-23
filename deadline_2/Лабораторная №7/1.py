def sum_numbers(*args: int | float) -> int | float:
    """Возвращает сумму произвольного количества чисел.

    Args:
        *args: Целые или вещественные числа.

    Returns:
        Сумма переданных чисел или 0, если аргументов нет.
    """
    return sum(args)


print(sum_numbers(1, 2, 3, 4, 5))
