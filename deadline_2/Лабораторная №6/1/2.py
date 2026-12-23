def simple_calculator(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            raise ZeroDivisionError("Деление на ноль невозможно.")
        return a / b
    raise ValueError("Неизвестный оператор.")


result = simple_calculator(10, 5, "*")
print(result)
