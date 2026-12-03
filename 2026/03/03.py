import itertools

from utils.parsing import parse_input


def parse_grid() -> tuple[set[tuple[int, int]], tuple[int, int]]:
    trees = set()
    max_x, max_y = 0, 0
    for y, line in enumerate(parse_input()):
        for x, c in enumerate(line):
            if c == "#":
                trees.add((x, y))
                max_x = max(x, max_x)
        max_y = max(y, max_y)
    return trees, (max_x, max_y)


def main1() -> int:
    trees, (max_x, max_y) = parse_grid()
    count_squares = 0
    for x, y in trees:
        max_square_size = min(max_x - x, max_y - y)
        for size in range(1, max_square_size + 1):
            corners = [
                (x + size, y),
                (x, y + size),
                (x + size, y + size),
            ]
            if all(pos in trees for pos in corners):
                count_squares += 1
    return count_squares


def main2() -> int:
    trees, _ = parse_grid()
    count_squares = 0

    sorted_trees = sorted(trees)
    for (x1, y1), (x2, y2) in itertools.combinations(sorted_trees, 2):
        if y2 <= y1:
            continue

        dx, dy = x2 - x1, y2 - y1
        corners = [(x1 - dy, y1 + dx), (x2 - dy, y2 + dx)]
        if all(pos in trees for pos in corners):
            count_squares += 1
    return count_squares
