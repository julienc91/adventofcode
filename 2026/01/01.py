import math
from collections import Counter

from utils.parsing import parse_input


def get_sorted_ids() -> list[int]:
    counter = Counter(parse_input(int))
    return [i for i, _ in counter.most_common()]


def main1() -> int:
    sorted_ids = get_sorted_ids()
    return math.prod(sorted_ids[:3])


def main2() -> int:
    sorted_ids = get_sorted_ids()
    return math.prod(sorted_ids[-3:])
