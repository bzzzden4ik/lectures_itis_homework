from PIL import Image, ImageDraw

ker4 = ((-1, 2, -1),
        (-1, 2, -1),
        (-1, 2, -1))

ker8 = ((-1, -1, 2),
        (-1, 2, -1),
        (2, -1, -1))


def svertka(matrix, ker):
    summa = 0
    for i in range(len(matrix) - 2):
        for j in range(len(matrix[0]) - 2):
            value = 0
            for k in range(3):
                for l in range(3):
                    value += matrix[i + k][j + l] * ker[k][l]
            summa += abs(value)
    return summa


img = Image.open("digits.png").convert("RGB")
width, height = img.size

matrix = []
for y in range(height):
    row = []
    for x in range(width):
        r, g, b = img.getpixel((x, y))
        row.append(r)
    matrix.append(row)

size = 100 # Размер окна поиска цифр. Он должен быть чуть больше самой большой цифры. есть выбрать большое окно, то алгоритм не найдёт некоторые цифры, т.к. в таких окнах будут border = True, т.к. граница будет соприкасаться с другими цифрами
found = []

for top in range(0, height - size + 1, 2):
    for left in range(0, width - size + 1, 2):
        xs = []
        ys = []
        border = False

        for y in range(top, top + size):
            for x in range(left, left + size):
                if matrix[y][x] < 205:
                    xs.append(x)
                    ys.append(y)
                    if x == left or x == left + size - 1 or y == top or y == top + size - 1:
                        border = True

        if len(xs) > 0 and not border:
            box = (min(xs), min(ys), max(xs), max(ys))
            if box not in found:
                found.append(box)

draw = ImageDraw.Draw(img)

for x1, y1, x2, y2 in found:
    digit = []
    for y in range(y1 - 2, y2 + 3):
        digit.append(matrix[y][x1 - 2:x2 + 3])

    if svertka(digit, ker4) > svertka(digit, ker8):
        color = "red"
    else:
        color = "blue"

    side = max(x2 - x1, y2 - y1) + 8
    left = (x1 + x2 - side) // 2
    top = (y1 + y2 - side) // 2
    draw.rectangle((left, top, left + side, top + side), outline=color, width=2)

img.save("result.png")
print("Найдено цифр:", len(found))
