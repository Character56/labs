class Vector3D:
    __slots__ = ("x", "y", "z")

    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z


if __name__ == "__main__":
    vector = Vector3D(1, 2, 3)

    print("Координаты:", vector.x, vector.y, vector.z)
    print("Есть __dict__:", hasattr(vector, "__dict__"))

    try:
        vector.color = "red"
    except AttributeError as error:
        print("Нельзя добавить новый атрибут:", error)
