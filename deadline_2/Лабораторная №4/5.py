import re

print("Введите текст (пустая строка или конец ввода завершает ввод):")
lines = []
while True:
    try:
        line = input()
    except EOFError:
        break
    if not line:
        break
    lines.append(line)

text = " ".join(lines)
words = re.findall(r"[^\W\d_]+", text.lower())

if words:
    frequencies = {}
    for word in words:
        frequencies[word] = frequencies.get(word, 0) + 1

    top_words = sorted(frequencies.items(), key=lambda item: item[1], reverse=True)[:5]

    print("Список слов:", words)
    print("Самое длинное слово:", max(words, key=len))
    print("Самое короткое слово:", min(words, key=len))
    print(f"Средняя длина: {sum(len(word) for word in words) / len(words):.1f}")
    print("Топ-5 слов:", top_words)
else:
    print("В тексте нет слов.")
