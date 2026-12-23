def binary_search(arr, target):
    def search(left, right):
        if left > right:
            return -1

        middle = (left + right) // 2
        if arr[middle] == target:
            return middle
        if target < arr[middle]:
            return search(left, middle - 1)
        return search(middle + 1, right)

    return search(0, len(arr) - 1)


if __name__ == "__main__":
    my_list = [10, 20, 30, 40, 50, 60, 70]
    print(binary_search(my_list, 40))
    print(binary_search(my_list, 99))
