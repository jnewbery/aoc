import enum
import re
import sys


class EXIT_CODES(enum.Enum):
    # Must match EXIT_CODES in aoc/run_solvers.py
    SUCCESS = 0
    NOT_IMPLEMENTED = 38
    NO_INPUT = 39


def exit_not_implemented():
    sys.exit(EXIT_CODES.NOT_IMPLEMENTED.value)


def get_numbers(line: str) -> list[int]:
    return [int(x) for x in re.findall(r"\d+", line)]
