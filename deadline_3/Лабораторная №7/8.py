class SnakeCaseMeta(type):
    def __new__(mcs, name, bases, namespace):
        for attribute, value in namespace.items():
            if attribute.startswith("__") and attribute.endswith("__"):
                continue

            is_method = callable(value) or isinstance(
                value, (staticmethod, classmethod, property)
            )
            if is_method and any(char.isupper() for char in attribute):
                raise TypeError(
                    f"Метод {attribute} должен быть написан в snake_case!"
                )

        return super().__new__(mcs, name, bases, namespace)


if __name__ == "__main__":
    class GoodCode(metaclass=SnakeCaseMeta):
        def get_data(self):
            return "Данные получены"


    print(GoodCode().get_data())

    try:
        class BadCode(metaclass=SnakeCaseMeta):
            def GetData(self):
                pass
    except TypeError as error:
        print(error)
