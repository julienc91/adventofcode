from utils.parsing import parse_input


def find_pattern(barcode: str, pattern_length: int) -> bool:
    pattern: list[str] = ["?" for _ in range(pattern_length)]
    for i, c in enumerate(barcode):
        if c == "?":
            continue

        allowed = pattern[i % pattern_length]
        if allowed != "?" and c != allowed:
            return False

        pattern[i % pattern_length] = c
    return True


def process_barcode(barcode: str) -> int:
    return next(i for i in range(1, len(barcode) + 1) if find_pattern(barcode, i))


def main1() -> int:
    return sum(process_barcode(code) for code in parse_input())


def main2() -> int:
    return process_barcode("".join(iter(parse_input())))
