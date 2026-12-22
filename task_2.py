def get_hash(string, p, m):
    current_hash = 0
    for char in string:
        current_hash = (current_hash * p + ord(char)) % m
    return current_hash


def set_group(hash_value, groups, m):
    group_index = hash_value * 80 // m
    groups[group_index] += 1


def read_file(file, P, M, groups):
    lines = set()
    for line in file:
        line = line.strip()
        lines.add(line)

    for line in lines:
        if line:
            hash_value = get_hash(line, P, M)
            set_group(hash_value, groups, M)


def view_groups(groups):
    for i in range(len(groups)):
        print(f"Group {i}: {groups[i]} lines")


def draw_histogram(groups, height=20):
    RECTANGLE = "\u2588"
    RESET = "\u001B[0m"

    top = max(groups)

    for row in range(height, 0, -1):
        for value in groups:
            if value * height > top * (row - 1):
                red = 255 * value // top
                blue = 255 - red
                color = f"\u001B[38;2;{red};0;{blue}m"
                print(color + RECTANGLE, end="")
            else:
                print(" ", end="")
        print(RESET)

    print("-" * len(groups))
    print("Максимум в группе:", top, "--- Минимум в группе:", min(groups), "--- Среднее значение:", sum(groups) / len(groups))

# Для русского 10_008_329, 1_000_074_169
# Для английского 10_008_329, 1_000_074_169
P, M = 10_008_329, 1_000_074_169
groups = [0 for _ in range(80)]

file = open("english.txt")

read_file(file, P, M, groups)
draw_histogram(groups)