def power(a, n):
    if n == 0:
        return 1
    if n < 0:
        return 1 / power(a, -n)

    half = power(a, n // 2)
    if n % 2 == 0:
        return half * half
    return a * half * half


if __name__ == "__main__":
    print(power(2, 3))
    print(power(5, 0))
