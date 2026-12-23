colors = {
    "красный": (255, 0, 0),
    "зелёный": (0, 255, 0),
    "синий": (0, 0, 255),
    "белый": (255, 255, 255),
    "чёрный": (0, 0, 0),
    "жёлтый": (255, 255, 0),
}

color1 = colors["красный"]
color2 = colors["синий"]

mixed = tuple((a + b) // 2 for a, b in zip(color1, color2))
inverted = tuple(255 - channel for channel in colors["зелёный"])

print("Красный:", color1)
print("Синий:", color2)
print("Смешанный цвет:", mixed)
print("Инверсия зелёного:", inverted)
