import argparse
import datetime
from zoneinfo import ZoneInfo

import requests

from aoc.paths import CONFIG_DIR, INPUTS_DIR
from aoc.utils import PUZZLES, iter_year_days

BASE_URL = "https://adventofcode.com/"

# Puzzles unlock at midnight US Eastern time on each day of December.
RELEASE_TZ = ZoneInfo("America/New_York")


class FetchError(Exception):
    """The server refused a request for a puzzle input."""


def get_input(year: int, day: int, cookie: dict[str, str]) -> str:
    url = f"{BASE_URL}{year}/day/{day}/input"
    resp = requests.get(url, cookies=cookie)
    if resp.status_code != 200:
        raise FetchError(f"Failed to get input for {year} day {day}. {resp.status_code}: {resp.text}")

    return resp.text


def is_released(year: int, day: int, now: datetime.datetime | None = None) -> bool:
    """Whether the puzzle for the given year and day has been released."""
    release = datetime.datetime(year, 12, day, tzinfo=RELEASE_TZ)
    return (now or datetime.datetime.now(RELEASE_TZ)) >= release


def _main(in_year: int | None, in_day: int | None, overwrite: bool):
    cookies = {}
    with open(CONFIG_DIR / "cookie.txt") as f:
        cookie_str = f.read().strip()
        for cookie_pair in cookie_str.split("; "):
            key, value = cookie_pair.split("=")
            cookies[key] = value

    if in_year and in_year not in PUZZLES:
        raise ValueError(f"Year must be one of {sorted(PUZZLES.keys())}")
    if in_day is not None:
        max_day = PUZZLES[in_year] if in_year else max(PUZZLES.values())
        if not 1 <= in_day <= max_day:
            raise ValueError(f"Day must be between 1 and {max_day}" + (f" for {in_year}" if in_year else ""))

    for year, day in iter_year_days():
        if in_year and year != in_year:
            continue
        if in_day and day != in_day:
            continue

        if not is_released(year, day):
            print(f"Skipping input for {year} day {day} - it's in the future")
            continue
        # Be considerate of the server - request inputs serially
        input_file = INPUTS_DIR / "full" / f"{year}{day:02}.txt"

        if input_file.exists() and not overwrite:
            print(f"Input file for {year} day {day} already exists")
            continue

        try:
            input_text = get_input(year, day, cookies)
        except (FetchError, requests.RequestException) as e:
            print(e)
            continue

        first_line = input_text.splitlines()[0]
        if len(first_line) > 30:
            first_line = first_line[:30] + " ..."
        print(f"Writing input file for {year} day {day}: {first_line}")
        with open(input_file, "w") as f:
            f.write(input_text)


def add_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--year", "-y", type=int, default=None, help="Year of the advent of code")
    parser.add_argument("--day", "-d", type=int, default=None, help="Day of the advent of code")
    parser.add_argument(
        "--overwrite", "-o", action="store_true", default=False, help="Overwrite the input file if it exists"
    )


def main(args: argparse.Namespace) -> None:
    _main(args.year, args.day, args.overwrite)
