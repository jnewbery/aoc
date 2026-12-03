from collections import Counter
from math import prod


def part1(ll: list[str]) -> str:
    c = Counter(ll)
    return str(prod(int(id[0]) for id in c.most_common(3)))


def part2(ll: list[str]) -> str:
    c = Counter(ll)
    return str(prod(int(id[0]) for id in c.most_common()[-3:]))
