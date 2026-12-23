grades = []
grades.append(5)
grades.append(4)
grades.append(3)
grades.append(5)
grades.append(2)

print("Текущие оценки:", grades)
grades.pop(0)
grades.pop()
print("Средний балл:", sum(grades) / len(grades))
print("Итоговые оценки:", grades)
