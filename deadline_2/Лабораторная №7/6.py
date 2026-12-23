from typing import TypeVar

T = TypeVar("T")


def find_common_elements(list1: list[T], list2: list[T]) -> list[T]:
    """Находит общие элементы двух списков без повторений.

    Args:
        list1: Первый список элементов.
        list2: Второй список элементов.

    Returns:
        Новый список уникальных общих элементов в порядке первого списка.
    """
    common = []
    for element in list1:
        if element in list2 and element not in common:
            common.append(element)
    return common


list1 = [1, 2, 3, 4, 5, 5]
list2 = [4, 5, 6, 7, 8, 5]
common = find_common_elements(list1, list2)
print(common)
