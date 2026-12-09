from collections import defaultdict

from utils.parsing import parse_input

MAPPING = {
    ".": ".",
    "|": "|",
    "-": "─",
    "7": "┐",
    "L": "└",
    "F": "┌",
    "J": "┘",
    "#": "█",
}

PRINT_TIMES = {
    "|": 2,
    "─": 3,
    "┌": 5,
    "┐": 7,
    "└": 11,
    "┘": 13,
}


def parse_grid() -> list[str]:
    grid = []
    for line in parse_input():
        row = ""
        for c in line:
            row += MAPPING[c]
        grid.append(row)
    return grid


def find_candidates(
    pos: tuple[int, int], grid: list[str], candidates: dict[tuple[int, int], set[str]]
) -> set[str] | None:
    x, y = pos
    value = grid[y][x]
    current_candidates_for_pos = candidates[pos]
    if len(current_candidates_for_pos) <= 1:
        return None

    if value != ".":
        res = {value}
        assert res.issubset(current_candidates_for_pos)
        return None if res == current_candidates_for_pos else res

    left = candidates[x - 1, y]
    right = candidates[x + 1, y]
    top = candidates[x, y - 1]
    bottom = candidates[x, y + 1]

    new_candidates = set("|─┐└┌┘")
    if not (set("─┌└") & left):
        new_candidates -= set("─┐┘")
    if left and left <= set("─┌└"):
        new_candidates -= set("|┌└")

    if not (set("─┐┘") & right):
        new_candidates -= set("─┌└")
    if right and right <= set("─┐┘"):
        new_candidates -= set("|┐┘")

    if not (set("|┐┌") & top):
        new_candidates -= set("|┘└")
    if top and top <= set("|┐┌"):
        new_candidates -= set("─┐┌")

    if not (set("|┘└") & bottom):
        new_candidates -= set("|┐┌")
    if bottom and bottom <= set("|┘└"):
        new_candidates -= set("─┘└")

    assert new_candidates.issubset(current_candidates_for_pos), (
        new_candidates,
        current_candidates_for_pos,
        x,
        y,
    )
    return None if new_candidates == current_candidates_for_pos else new_candidates


def print_grid(grid, candidates):
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            value = grid[y][x]
            if value != ".":
                print(value, end="")
                assert candidates[x, y] == ({value} if value != "█" else set())
            else:
                if len(candidates[x, y]) == 0:
                    print("█", end="")
                elif len(candidates[x, y]) == 1:
                    char = list(candidates[x, y])[0]
                    print(char, end="")
                else:
                    print("?", end="")
        print()

    print()
    print(candidates[1, 0])


def main1() -> int:
    grid = parse_grid()
    candidates = defaultdict(set)
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            value = grid[y][x]
            if value != ".":
                candidates[x, y] = {value} if value != "█" else set()
            else:
                candidates[x, y] = set("|─┐└┌┘")

    while True:
        found_at_least_one = False
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                res = find_candidates((x, y), grid, candidates)
                if res is not None:
                    candidates[x, y] = res
                    found_at_least_one = True

        if not found_at_least_one:
            break

    print_grid(grid, candidates)

    total = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            value = grid[y][x]
            if value == "█":
                continue

            candidates_for_pos = candidates[x, y]
            if len(candidates_for_pos) != 1:
                continue

            value = candidates_for_pos.pop()
            total += PRINT_TIMES[value] * (1 + y + x * 1_000)
    return total


def main2() -> int:
    pass
