import random

field = [[" ", " ", " "],
         [" ", " ", " "],
         [" ", " ", " "]]


def show_field():
    print("   0  1  2")
    for i, row in enumerate(field):
        print(i, " ", "  ".join(cell if cell != " " else "_" for cell in row), sep="")


def check_win(player):
    for i in range(3):
        if all(field[i][j] == player for j in range(3)):
            return True
        if all(field[j][i] == player for j in range(3)):
            return True
    return (all(field[i][i] == player for i in range(3))
            or all(field[i][2 - i] == player for i in range(3)))


def free_cells():
    return [(i, j) for i in range(3) for j in range(3) if field[i][j] == " "]


while True:
    mode = input("1 - два игрока, 2 - против компьютера: ")
    if mode in ("1", "2"):
        break
    print("Выберите 1 или 2.")

player = "X"
show_field()

while True:
    if mode == "2" and player == "O":
        row, col = random.choice(free_cells())
        print(f"Ход компьютера O: {row},{col}")
    else:
        try:
            row, col = map(int, input(f"Ход игрока {player} (строка,столбец): ").split(","))
        except ValueError:
            print("Введите два числа через запятую.")
            continue

        if not (0 <= row <= 2 and 0 <= col <= 2):
            print("Координаты должны быть от 0 до 2.")
            continue
        if field[row][col] != " ":
            print("Клетка уже занята.")
            continue

    field[row][col] = player
    show_field()

    if check_win(player):
        print(f"Победил игрок {player}!")
        break
    if not free_cells():
        print("Ничья!")
        break

    player = "O" if player == "X" else "X"
