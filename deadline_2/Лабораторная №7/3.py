def calc_avg(numbers: list[int | float]) -> float:
    """Вычисляет среднее арифметическое чисел.

    Args:
        numbers: Список целых или вещественных чисел.

    Returns:
        Среднее арифметическое или 0.0 для пустого списка.
    """
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


def fmt_fio(parts: list[str], capitalize: bool = True) -> str:
    """Объединяет части ФИО в одну строку.

    Args:
        parts: Список строк с частями ФИО.
        capitalize: Если True, делает первые буквы слов заглавными.

    Returns:
        Строка с ФИО, части которого разделены пробелами.
    """
    fio = " ".join(parts)
    if capitalize:
        return fio.title()
    return fio


def filter_scores(data_dict: dict[str, int | float],
                  min_value: int | float) -> dict[str, int | float]:
    """Отбирает оценки не ниже заданного значения.

    Args:
        data_dict: Словарь, где ключи — названия, а значения — числа.
        min_value: Минимальное допустимое значение оценки.

    Returns:
        Новый словарь с подходящими оценками.
    """
    result = {}
    for key, value in data_dict.items():
        if value >= min_value:
            result[key] = value
    return result


print(calc_avg([10, 20, 30, 40]))
print(fmt_fio(["петров", "иван", "сергеевич"]))
print(fmt_fio(["сидорова", "анна", "валерьевна"], capitalize=False))
scores = {"math": 95, "history": 78, "english": 88, "art": 92}
print(filter_scores(scores, 90))
