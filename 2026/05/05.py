import itertools
from functools import reduce


def apply(value: int, button: str) -> int:
    button = button[1:-1]
    if button == "oct":
        return int(oct(value)[2:])
    if button == "bksp":
        return value // 10
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        left, right = map(int, button.split("->"))
        return int(str(value).replace(str(left), str(right)))
    return value * 10 + int(button)


def apply_with_limit(value: int, button: str) -> int:
    new_value = apply(value, button)
    if new_value >= 10_000:
        return value
    return new_value


def main1() -> int:
    buttons = input().split(" ")
    return sum(
        {
            reduce(apply, sequence, 0)
            for sequence in itertools.product(buttons, repeat=3)
        }
    )


def main2() -> int:
    buttons = input().split(" ")

    seen: set[int] = set()
    queue: list[tuple[int, str]] = [(0, button) for button in buttons]
    while queue:
        value, button = queue.pop()
        new_value = apply_with_limit(value, button)
        if new_value not in seen:
            seen.add(new_value)
            queue += [(new_value, button) for button in buttons]

    return sum(seen)
