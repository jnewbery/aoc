"""Locations of the repository's data and solver directories.

The aoc package is installed in editable mode (uv's default for workspace
packages), so this file stays inside the repository and paths are resolved
relative to it, whatever the current working directory.
"""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

CONFIG_DIR = REPO_ROOT / ".config"
INPUTS_DIR = REPO_ROOT / "inputs"
RESULTS_DIR = REPO_ROOT / "results"
SOLUTIONS_DIR = REPO_ROOT / "solutions"
SOLVERS_DIR = REPO_ROOT / "solvers"
