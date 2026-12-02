from utils import exit_not_implemented
from itertools import pairwise

COLORS = "roygbv"

def step_distance(step: tuple[str, str]) -> int:
    return (COLORS.index(step[1]) - COLORS.index(step[0]) - 1) % len(COLORS) + 1

def part1(ll: list[str]) -> str:
    steps = [step_distance(step) for step in pairwise(COLORS[0] + ll[0])]
    return str(sum(steps))

def part2(ll: list[str]) -> str:
    exit_not_implemented()
    del ll
    return ""
