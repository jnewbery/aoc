#!/usr/bin/env python3
import argparse
import importlib
import inspect
import json
import os
import sys
import time
from pathlib import Path

from utils import EXIT_CODES


def get_puzzle_input(puzzle: str, test: bool) -> list[str]:
    if test:
        input_dir = Path(__file__).parent.parent.parent / "inputs" / "test"
    else:
        input_dir = Path(__file__).parent.parent.parent / "inputs" / "full"

    if os.path.exists(input_dir / f"{puzzle[0:6]}_{puzzle[6]}.txt"):
        input_file = input_dir / f"{puzzle[0:6]}_{puzzle[6]}.txt"
    elif os.path.exists(input_dir / f"{puzzle[0:6]}.txt"):
        input_file = input_dir / f"{puzzle[0:6]}.txt"
    else:
        sys.exit(EXIT_CODES.NO_INPUT.value)

    with open(input_file) as f:
        return f.read().splitlines()


def main(args: argparse.Namespace) -> None:
    puzzle = args.puzzle
    if not os.path.exists(Path(__file__).parent / f"{puzzle[:6]}.py"):
        print(f"{puzzle}.py not found")
        sys.exit(EXIT_CODES.NOT_IMPLEMENTED.value)

    puzzle_input = get_puzzle_input(puzzle, args.test)
    solver = importlib.import_module(puzzle[:6])
    func = getattr(solver, f"part{puzzle[6]}")
    # Older solvers don't take an args parameter: only pass it to those that do.
    kwargs = {"args": args} if "args" in inspect.signature(func).parameters else {}
    start = time.time_ns()
    try:
        sol = func(puzzle_input, **kwargs)
    except NotImplementedError:
        sys.exit(EXIT_CODES.NOT_IMPLEMENTED.value)

    execution_time = time.time_ns() - start
    if args.verbose:
        print(json.dumps({"solution": str(sol), "execution_time": f"{int(execution_time // 1e3)}"}))
    else:
        print(str(sol))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("puzzle", help="Which puzzle to run, in format YYYYDDP.")
    parser.add_argument(
        "-t", "--test", action="store_true", default=False, help="Run solver on test input. Defaults to false"
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        default=False,
        help="Print solution and execution information as JSON. Defaults to false",
    )
    parser.add_argument(
        "-V",
        "--visualize",
        action="store_true",
        default=False,
        help="Enable visualization hooks for supported puzzles.",
    )

    args = parser.parse_args()

    if len(args.puzzle) != 7:
        print("Puzzle must be in format YYYYDDP.")
        sys.exit(1)

    main(args)
