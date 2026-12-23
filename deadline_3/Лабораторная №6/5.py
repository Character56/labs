class SmartList(list):
    def __getitem__(self, index):
        if isinstance(index, int) and index < 0:
            index = -index - 1
        return super().__getitem__(index)


if __name__ == "__main__":
    sl = SmartList([10, 20, 30])
    print(sl[0])
    print(sl[-1])
    print(sl[-2])
