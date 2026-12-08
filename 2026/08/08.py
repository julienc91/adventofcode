from math import isqrt


def parse_input() -> tuple[str, int, int]:
    seed = input().removeprefix("Seed: ")
    start = int(input().removeprefix("Password start: "))
    length = int(input().removeprefix("Password length: "))
    return seed, start, length


def main1() -> str:
    seed, start, length = parse_input()

    text = seed
    step = 0
    while len(text) <= start + length:
        part = text[step : 2 * step + 1]
        text += part[::-1]
        step += 1

    return text[start - 1 : start - 1 + length]


def main2() -> str:
    seed, start, length = parse_input()
    seed_length = len(seed)
    start += 1_00_000_000_000_000

    # abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
    # 123456789012345678901234567890123456789012345678901234567890
    # 0        1         2         3         4         5         6
    # -----                                                        6
    # 1----1                                                       7
    # -22---22                                                     9
    # --333---333                                                  12
    # ---4444----4444                                              16
    # ----55555------55555                                         21
    # -----666666---------666666                                   27
    # ------7777777-------------7777777                            34
    # -------88888888------------------88888888                    42
    # --------999999999------------------------999999999           51
    # ---------0000000000-------------------------------0000000000 61

    def char_at(n: int) -> str:
        while n > seed_length:
            m = n - seed_length
            k = (isqrt(8 * m + 1) - 1) // 2  # largest k with k(k+1)/2 <= m
            if k * (k + 1) // 2 < m:
                k += 1  # smallest k with k(k+1)/2 >= m
            end = seed_length + k * (k + 1) // 2
            n = k + (end - n)
        return seed[n - 1]

    return "".join(char_at(i) for i in range(start, start + length))
