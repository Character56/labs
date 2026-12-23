from decimal import Decimal


def my_range(start, end, step=1):
    if step == 0:
        raise ValueError("Шаг не может быть равен нулю.")

    current = Decimal(str(start))
    stop = Decimal(str(end))
    delta = Decimal(str(step))
    index = 0

    while (delta > 0 and current < stop) or (delta < 0 and current > stop):
        if index == 0:
            yield start
        elif isinstance(start, int) and isinstance(step, int):
            yield int(current)
        else:
            yield float(current)
        current += delta
        index += 1


if __name__ == "__main__":
    for i in my_range(1, 3, 0.5):
        print(i)
