def squares_gen(n):
    for number in range(1, n + 1):
        yield number ** 2


if __name__ == "__main__":
    for val in squares_gen(4):
        print(val)
