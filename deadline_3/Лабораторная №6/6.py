from decimal import Decimal


class Frange:
    def __init__(self, start, stop, step):
        if step == 0:
            raise ValueError("Шаг не может быть равен нулю.")

        self.start = start
        self.current = Decimal(str(start))
        self.stop = Decimal(str(stop))
        self.step = Decimal(str(step))
        self.first = True
        self.integer_step = isinstance(start, int) and isinstance(step, int)

    def __iter__(self):
        return self

    def __next__(self):
        if self.step > 0 and self.current >= self.stop:
            raise StopIteration
        if self.step < 0 and self.current <= self.stop:
            raise StopIteration

        if self.first:
            value = self.start
            self.first = False
        elif self.integer_step:
            value = int(self.current)
        else:
            value = float(self.current)

        self.current += self.step
        return value


if __name__ == "__main__":
    for x in Frange(1, 3, 0.5):
        print(x)
