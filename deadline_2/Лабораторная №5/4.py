import re

text = input("Введите текст: ")
words = set(re.findall(r"[^\W\d_]+", text.lower()))
long_words = {word for word in words if len(word) > 5}
has_keywords = bool(words & {"python", "programming"})

print("Уникальные слова:", len(words))
print("Длинные слова:", long_words)
print("Найдены ключевые слова:", has_keywords)
