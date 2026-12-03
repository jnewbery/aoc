from collections import Counter
from itertools import pairwise

COLORS = "roygbv"


def step_distance(step: tuple[str, str]) -> int:
    return (COLORS.index(step[1]) - COLORS.index(step[0]) - 1) % len(COLORS) + 1


def get_score(program: str) -> int:
    steps = [step_distance(step) for step in pairwise(COLORS[0] + program)]
    return sum(steps)


def part1(ll: list[str]) -> str:
    score = get_score(ll[0])
    return str(score)


def part2(ll: list[str]) -> str:
    preferred_order = [COLORS[0]] + list(reversed(COLORS[1:]))
    program = list(ll[0])
    program.sort(key = lambda x: preferred_order.index(x))
    score = get_score("".join(program))
    return str(score)
