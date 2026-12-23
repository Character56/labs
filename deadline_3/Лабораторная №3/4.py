def find_max(arr):
    if not arr:
        raise ValueError("Список не должен быть пустым.")

    def search(left, right):
        if left == right:
            return arr[left]

        middle = (left + right) // 2
        left_max = search(left, middle)
        right_max = search(middle + 1, right)
        return left_max if left_max > right_max else right_max

    return search(0, len(arr) - 1)


if __name__ == "__main__":
    numbers = [3, 7, 1, 9, 4, 2]
    print(find_max(numbers))
