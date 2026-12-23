students = [
    ("Анна", 21, 4.5),
    ("Петр", 22, 4.2),
    ("Мария", 19, 4.8),
    ("Иван", 20, 3.9),
    ("Ольга", 18, 4.6),
]

print("Студенты старше 20 лет:")
for name, age, grade in students:
    if age > 20:
        print(f"- {name} ({age}), средний балл: {grade}")

best_student = max(students, key=lambda student: student[2])
print(f"\nЛучший студент: {best_student[0]}, средний балл: {best_student[2]}")

print("\nСтуденты по имени:")
for name, age, grade in sorted(students, key=lambda student: student[0]):
    print(f"- {name} ({age}), средний балл: {grade}")
