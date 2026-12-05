from collections.abc import Iterator

from utils.enums import Direction
from utils.parsing import parse_input


def _get_next_direction(direction: Direction, track: str, count: int) -> Direction:
    match track:
        case "|" | "-":
            return direction
        case "/":
            if direction in (Direction.TOP, Direction.BOTTOM):
                return direction.turn_right()
            return direction.turn_left()
        case "\\":
            if direction in (Direction.TOP, Direction.BOTTOM):
                return direction.turn_left()
            return direction.turn_right()
        case "+":
            if count % 3 == 0:
                return direction.turn_left()
            elif count % 3 == 1:
                return direction
            return direction.turn_right()
    raise ValueError(track)


class Train:
    def __init__(self, x: int, y: int, direction: Direction):
        self.x = x
        self.y = y
        self.direction = direction
        self.count = 0

    @property
    def position(self) -> tuple[int, int]:
        return self.x, self.y

    def _get_track_symbol(self, grid) -> str:
        return grid[self.y][self.x]

    def move(self, grid: list[list[str]]) -> None:
        self.x, self.y = self.direction.move(self.x, self.y)
        track_symbol = self._get_track_symbol(grid)

        self.direction = _get_next_direction(self.direction, track_symbol, self.count)
        if track_symbol == "+":
            self.count += 1


def symbol_to_direction(symbol: str):
    return {
        "^": Direction.TOP,
        "v": Direction.BOTTOM,
        "<": Direction.LEFT,
        ">": Direction.RIGHT,
    }[symbol]


def parse_grid() -> tuple[list[list[str]], list[Train]]:
    grid: list[list[str]] = []
    trains: list[Train] = []
    for y, line in enumerate(parse_input()):
        row = []
        for x, c in enumerate(line):
            if c in ("|", "-", "/", "\\", "+", " "):
                row.append(c)
            elif c in ("^", "v"):
                row.append("|")
                trains.append(Train(x, y, symbol_to_direction(c)))
            elif c in ("<", ">"):
                row.append("-")
                trains.append(Train(x, y, symbol_to_direction(c)))
            else:
                raise ValueError(f"Invalid character: {c}")

        grid.append(row)
    return grid, trains


def iterate(
    grid: list[list[str]], trains: list[Train]
) -> Iterator[tuple[Train, Train]]:
    positions = {train.position: train for train in trains}
    sorted_trains = sorted(trains, key=lambda t: (t.y, t.x))
    for train in sorted_trains:
        if train.position not in positions:
            continue

        positions.pop(train.position)
        train.move(grid)
        if train.position in positions:
            yield train, positions[train.position]
            positions.pop(train.position)
        else:
            positions[train.position] = train


def main1() -> str:
    grid, trains = parse_grid()
    collision = None
    while collision is None:
        collision = next(iterate(grid, trains), None)
    return f"{collision[0].x},{collision[0].y}"


def main2() -> str:
    grid, trains = parse_grid()
    while len(trains) > 1:
        for t1, t2 in iterate(grid, trains):
            trains = [train for train in trains if train not in (t1, t2)]

    [train] = trains
    return f"{train.x},{train.y}"
