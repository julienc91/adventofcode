import itertools
from collections import Counter

PATTERN = "roygbv"


def _get_distance_map() -> dict[tuple[str, str], int]:
    distance_map = {}
    for i, n in enumerate(PATTERN):
        for m in PATTERN:
            distance_map[(n, m)] = (PATTERN[i + 1 :] + PATTERN).index(m) + 1
    return distance_map


def get_distance(program: str) -> int:
    distance_map = _get_distance_map()
    return sum(distance_map[(c1, c2)] for c1, c2 in itertools.pairwise("r" + program))


def main1() -> int:
    return get_distance(input())


def main2() -> int:
    counter = Counter(input())
    worst_pattern = PATTERN[0] + PATTERN[1:][::-1]
    worst_program = "".join(c * counter[c] for c in worst_pattern)
    return get_distance(worst_program)
