"""The `aoc` command line: one subcommand per runner tool."""

import argparse

from aoc import add_solution, get_inputs, print_results, run_solvers

COMMANDS = {
    "run": (run_solvers, "Build and run solvers, check their solutions and save the results."),
    "results": (print_results, "Print previously saved results."),
    "fetch": (get_inputs, "Download puzzle inputs."),
    "add-solution": (add_solution, "Record the correct solutions for a day."),
}


def main() -> None:
    parser = argparse.ArgumentParser(prog="aoc", description="Advent of Code solver runner.")
    subparsers = parser.add_subparsers(dest="command", metavar="COMMAND")
    for name, (module, help_text) in COMMANDS.items():
        subparser = subparsers.add_parser(name, help=help_text, description=help_text)
        module.add_arguments(subparser)
        subparser.set_defaults(func=module.main)

    args = parser.parse_args()
    if args.command is None:
        parser.print_help()
        return
    args.func(args)
