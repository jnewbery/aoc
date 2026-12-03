### Advent of Code

Solvers for [Advent of Code](https://adventofcode.com/) puzzles.

#### Files

- `aoc/` is the runner: the `aoc` command, which builds and runs the solvers,
  checks their solutions, and downloads inputs.
- `inputs/` contains test and full inputs for each day. Full inputs are
  gitexcluded, so you'll need to download them using `aoc fetch`.
- `solvers/` contains solvers for each day. Different languages have their
  own subdirectories.
- `solutions/` contains solutions for my inputs. Users have different inputs
  and solutions, so don't copy them. You can use `aoc add-solution` to add
  your own solutions.
- `/.config` contains configuration files.

#### Setup

The repository is a [uv workspace](https://docs.astral.sh/uv/concepts/projects/workspaces/)
containing the runner and the Python solvers. To install both into `.venv`:

```sh
uv sync --all-packages
```

#### Execution

Run `uv run aoc -h` to list the commands (or just `aoc -h` with `.venv`
activated). Each command has its own help, eg `aoc run -h`.

To run the solvers, run:

```sh
uv run aoc run YYYYDDP [-i <implementation>] [-t]
```

Where `YYYYDDP` is the puzzle identifier. Any prefix is acceptable, eg
`aoc run 2019` will run all 2019 puzzles, and `aoc run 201901` will run
both parts of day 1 of 2019. The `-i` flag can be used to specify the
implementation to run, and the `-t` flag can be used to run the tests.

Before running, the solvers for each language used are built by running
`solvers/<lang>/build.sh` (for languages that have one). If a build fails,
nothing is run. Pass `--no-build` to skip this step.

To print previously saved results from `results/*.json`, run:

```sh
uv run aoc results YYYYDDP [-t] [-f <table|grid>]
```

To download inputs, or record the correct solutions for a day, run:

```sh
uv run aoc fetch [-y YYYY] [-d DD]
uv run aoc add-solution [-y YYYY] [-d DD] [-t]
```
