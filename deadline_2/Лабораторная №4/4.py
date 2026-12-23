temperatures = [15, 18, 12, 20, 16, 14, 19, 17, 13, 21, 15, 16, 18, 20]

average = sum(temperatures) / len(temperatures)
above_average = [temp for temp in temperatures if temp > average]
fahrenheit = [round(temp * 9 / 5 + 32, 1) for temp in temperatures]

print("Температуры:", temperatures)
print(f"Максимальная: {max(temperatures)}°C")
print(f"Минимальная: {min(temperatures)}°C")
print(f"Средняя: {average:.1f}°C")
print("Дней выше средней:", len(above_average))
print("Температуры по возрастанию:", sorted(temperatures))
print("Температуры в Фаренгейтах:", fahrenheit)
