class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Зарплата не может быть отрицательной!")
        self._salary = value


if __name__ == "__main__":
    emp = Employee("John", 50000)
    try:
        emp.salary = -100
    except ValueError as error:
        print(error)

    emp.salary = 60000
    print(emp.salary)
