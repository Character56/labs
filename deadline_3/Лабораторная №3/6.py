def deep_flatten(lst):
    result = []

    def visit(items, index=0):
        if index == len(items):
            return
        element = items[index]
        if isinstance(element, list):
            visit(element)
        else:
            result.append(element)
        visit(items, index + 1)

    visit(lst)
    return result


if __name__ == "__main__":
    complex_lst = [1, [2, [3, 4], 5], 6, [[7], 8]]
    print(deep_flatten(complex_lst))
