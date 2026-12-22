"""Гистограмма полиномиальных хешей строк текста.

Запуск:  python hash_hist.py voina_i_mir.txt english.txt
Только уникальные строки:  python hash_hist.py --unique voina_i_mir.txt english.txt
"""
import os
import sys

BINS = 80      # интервалов по горизонтали
HEIGHT = 20    # высота графика в строках
BLOCK = "\u2588"
RESET = "\u001B[0m"

# Наборы параметров: (название, p, M)
PARAMS = [
    ("1) как в лекции", 31, 10**9 + 7),
    ("2) p больше алфавита", 1_000_003, 10**9 + 7),
    ("3) подобранное большое p", 131_542_403, 10**9 + 7),
]


def poly_hash(s, p, m):
    """Полиномиальный хеш по схеме Горнера."""
    h = 0
    for c in s:
        h = (h * p + ord(c)) % m
    return h


def read_lines(path):
    """Непустые строки файла. Пробуем UTF-8, затем Windows-1251."""
    for encoding in ("utf-8-sig", "cp1251"):
        try:
            with open(path, encoding=encoding) as f:
                return [line.strip() for line in f if line.strip()]
        except UnicodeDecodeError:
            continue
    sys.exit(f"Не удалось определить кодировку файла {path}")


def histogram(lines, p, m):
    counts = [0] * BINS
    for line in lines:
        # хеш из [0, M) переводим в номер интервала 0..BINS-1
        counts[poly_hash(line, p, m) * BINS // m] += 1
    return counts


def color(value, top):
    """Чем выше столбик, тем ближе цвет к красному (0xFF0000), чем ниже - к синему (0x0000FF)."""
    red = 255 * value // top
    return f"\u001B[38;2;{red};0;{255 - red}m"


def draw(counts):
    top = max(counts)
    # высота столбика; деление с округлением вверх, чтобы непустые были видны
    heights = [(c * HEIGHT + top - 1) // top for c in counts]
    for row in range(HEIGHT, 0, -1):
        label = top * row // HEIGHT
        cells = "".join(
            color(c, top) + BLOCK if h >= row else " "
            for c, h in zip(counts, heights)
        )
        print(f"{label:>7} |{cells}{RESET}")
    print(" " * 8 + "+" + "-" * BINS)
    print(" " * 9 + "0" + "M".rjust(BINS - 1))


def stats(counts):
    """Числовая оценка равномерности: хи-квадрат на одну степень свободы."""
    expected = sum(counts) / BINS
    chi2 = sum((c - expected) ** 2 / expected for c in counts)
    print(f"строк: {sum(counts)}, в среднем на интервал: {expected:.1f}, "
          f"min: {min(counts)}, max: {max(counts)}, "
          f"хи2/79: {chi2 / (BINS - 1):.2f}  (около 1 = равномерно)\n")


def main():
    args = sys.argv[1:]
    unique = "--unique" in args
    files = [a for a in args if a != "--unique"]
    if not files:
        sys.exit(__doc__)
    os.system("")  # включает ANSI-цвета в консоли Windows

    texts = []
    for path in files:
        lines = read_lines(path)
        if not lines:
            sys.exit(f"Файл {path} пуст")
        if unique:
            lines = list(dict.fromkeys(lines))
        texts.append((path, lines))

    for title, p, m in PARAMS:
        for path, lines in texts:
            print(f"=== {title}: p={p}, M={m} | {path} ===")
            counts = histogram(lines, p, m)
            draw(counts)
            stats(counts)


if __name__ == "__main__":
    main()
