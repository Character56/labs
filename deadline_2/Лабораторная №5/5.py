math_students = {"Alice", "Bob", "Charlie", "David"}
physics_students = {"Bob", "David", "Eve", "Frank"}
cs_students = {"Alice", "Charlie", "Eve", "Grace"}

all_students = math_students | physics_students | cs_students
all_three = math_students & physics_students & cs_students
only_one = ((math_students - physics_students - cs_students)
            | (physics_students - math_students - cs_students)
            | (cs_students - math_students - physics_students))

print("Все три курса:", all_three)
print("Только один курс:", only_one)
print("Математика но не физика:", math_students - physics_students)
print("Всего студентов:", len(all_students))
