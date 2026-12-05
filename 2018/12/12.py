from collections import defaultdict

from utils.parsing import parse_input


def parse_state() -> dict[int, str]:
    state_str = input().removeprefix("initial state: ")
    state_map = defaultdict(lambda: ".")
    for i, val in enumerate(state_str):
        if val == "#":
            state_map[i] = val
    return state_map


def parse_mapping() -> dict[str, str]:
    input()
    mapping = {}
    for line in parse_input():
        left, right = line.split(" => ")
        mapping[left] = right
    return mapping


def next_generation(state, mapping) -> dict:
    left = min(state.keys()) - 2
    right = max(state.keys()) + 3
    new_state = defaultdict(lambda: ".")

    for i in range(left, right):
        segment = "".join(state[i + di] for di in range(-2, +3))
        new_value = mapping.get(segment, ".")
        if new_value == "#":
            new_state[i] = new_value

    return new_state


def main1() -> int:
    state = parse_state()
    mapping = parse_mapping()

    for _ in range(20):
        state = next_generation(state, mapping)

    return sum(state.keys())


def main2() -> int:
    state = parse_state()
    mapping = parse_mapping()
    base_value, stable_diff = -1, -1

    for _ in range(1000):
        prev_value = sum(state.keys())
        state = next_generation(state, mapping)

        base_value = sum(state.keys())
        stable_diff = base_value - prev_value

    return base_value + stable_diff * (50_000_000_000 - 1000)
