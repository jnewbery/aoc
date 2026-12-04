#!/usr/bin/env bash
# Create a new Python solver, solvers/py/YYYYDD.py, from a template.
set -euo pipefail

if [[ $# -ne 1 || ! $1 =~ ^[0-9]{6}$ ]]; then
    echo "Usage: $0 YYYYDD" >&2
    exit 1
fi

SOLVER="$(cd "$(dirname "$0")" && pwd)/$1.py"
if [[ -e $SOLVER ]]; then
    echo "$SOLVER already exists" >&2
    exit 1
fi

cat > "$SOLVER" <<'EOF'
from utils import exit_not_implemented


def part1(ll: list[str], args=None) -> str:
    del args
    exit_not_implemented()
    del ll
    return ""


def part2(ll: list[str], args=None) -> str:
    del args
    exit_not_implemented()
    del ll
    return ""
EOF

echo "Created $SOLVER"
