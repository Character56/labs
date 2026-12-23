numbers = [12, 57, 8, 91, 44, 63, 26, 75, 100, 33]

even_numbers = [number for number in numbers if number % 2 == 0]
large_numbers = [number for number in numbers if number > 50]

print("Исходный список:", numbers)
print("Чётные числа:", even_numbers)
print("Числа больше 50:", large_numbers)
